import json, subprocess, sys, time
W=sys.argv[1]
P="https://getapib.org/image/"
MESA=P+"9998203233636733-69de1af9-fae5-4053-a3dc-166574c27a51-prod-mesa.jpg"
MANO=P+"9998203233637145-d1aba222-7368-4f19-948d-554cf2c3ea35-prod-mano.jpg"
CAJA=P+"9998203233637544-e91af1dd-1987-4067-9d72-00c2dea1d70a-prod-caja.jpg"
KIDS=P+"9998203233636273-185cb405-61c3-476b-9119-268ffab63bf6-pop-n2-juegan-los-dos.webp"
PROD=("Reproduce the kids' video walkie-talkies EXACTLY as in the product reference photos: rounded rectangular pastel plastic body, "
 "one antenna on the top left, small front camera lens centered at the top, square screen, speaker grille with vertical slots at the bottom, side buttons. "
 "One is pastel pink, the other pastel light blue. Keep shape, proportions and colors identical. ")
KID=("The two children must be the same girl and boy as in the children reference image: Latina girl about 8 with long dark straight hair wearing a light pink t-shirt, "
 "and a boy about 9 with short dark brown hair wearing a navy blue t-shirt. Keep their faces consistent. ")
BASE="Vertical 9:16 smartphone UGC photo, realistic, natural warm indoor Christmas evening light, cozy Chilean living room with a decorated Christmas tree with warm lights. No text, no logos, no brand names, no watermark. "
shots={
"c1":([KIDS],"Medium shot, both children standing next to the Christmas tree pulling the same black smartphone between them in a tug-of-war, both frowning and shouting angrily at each other, mid-argument, dynamic handheld framing. No walkie-talkies in this image. "+KID),
"c2":([KIDS],"Close-up on the children's hands and faces: the black smartphone is slipping out of their tense hands, the girl is crying out upset, the boy grits his teeth pulling hard; tension, motion blur on the hands. No walkie-talkies in this image. "+KID),
"c3":([KIDS],"The two children sit on the living room rug, arms crossed and sulking, turned away from each other; an adult woman's hands (only hands and forearms visible, sweater sleeves) place a gift box wrapped in glossy red paper with a gold satin bow on the rug between them; both kids turn to look at it, surprised. "+KID),
"c4":([KIDS,CAJA,MESA],"The two children kneel on the rug over an opened white gift box with torn red wrapping paper around; inside the box a clear plastic tray holds the pink and the light blue walkie-talkie side by side; the girl reaches for the pink one, the boy for the light blue one, both with amazed open-mouth smiles. "+KID+PROD),
"c5":([KIDS,MESA,MANO],"The boy hides in a hallway behind a door frame, holding the light blue walkie-talkie near his mouth talking into it; its screen is ON showing the girl's smiling face; he grins mischievously. Christmas garland on the wall. "+KID+PROD),
"c6":([KIDS,MESA],"Both children hugging side by side next to the Christmas tree, smiling happily at the camera, each holding up their own walkie-talkie (girl pink, boy light blue) with lanyards. "+KID+PROD),
}
tasks={}
for k,(imgs,p) in shots.items():
    body={"model":"gemini-nano-banana-2.1","size":"9:16","n":1,"image_urls":imgs,"prompt":BASE+p}
    r=subprocess.run(["curl","-s","-m","120","https://api.apimart.ai/v1/images/generations","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: tasks[k]=json.loads(r)["data"][0]["task_id"]
    except Exception: print(k,"submit error",r)
print(tasks, flush=True)
done={}
for _ in range(60):
    for k,t in tasks.items():
        if k in done: continue
        r=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}")
        d=r.get("data",{}); s=d.get("status")
        if s=="completed":
            url=d["result"]["images"][0]["url"][0]
            subprocess.run(["curl","-s","-m","60","-o",f"{W}/out/{k}.png",url])
            done[k]=(url,d.get("credits_cost")); print(k,"ok",d.get("credits_cost"),flush=True)
        elif s=="failed":
            done[k]=None; print(k,"FAILED",json.dumps(d)[:400],flush=True)
    if len(done)==len(tasks): break
    time.sleep(8)
json.dump({"tasks":tasks,"done":done},open(f"{W}/stills.json","w"),indent=1)
