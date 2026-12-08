import json, subprocess, sys, time
W=sys.argv[1]
exec(open(f"{W}/stills.py").read().split("shots={")[0].split("W=sys.argv[1]")[1])
U={k:v[0] for k,v in json.load(open(f"{W}/stills.json"))["done"].items()}
GIRL=("The girl must be the same girl as in the reference images: Latina girl about 8 with long dark straight hair wearing a light pink t-shirt. Keep her face consistent. ")
MOM=("The mother: Latina woman about 35 with dark hair in a low ponytail, wearing the same beige knit sweater and jeans as the adult in the reference image. ")
shots={
"c7":([U["c4"],KIDS,MESA],"Vertical 9:16 smartphone UGC photo, realistic. Sunny summer evening in the backyard patio of a Chilean house, green grass, a lemon tree, string lights on the wall. The girl stands in the patio holding the pink walkie-talkie close to her mouth, answering loudly with a big confident smile, one hand on her hip. No text, no logos, no watermark. "+GIRL+PROD),
"c8":([U["c3"],U["c6"]],BASE+"The mother leans against a doorway with her arms softly crossed, smiling warmly and proudly, eyes shining, watching her two children play happily with their walkie-talkies in the softly blurred living room in the background. Medium close-up on her. "+MOM+KID),
"c9":([MESA,MANO,CAJA],BASE+"Product hero shot: the pink and the light blue walkie-talkie standing upright side by side on a wooden table in front of the blurred glowing Christmas tree, a little red ribbon and pine branch beside them, both screens ON showing a smiling child. Products placed in the upper-middle of the frame, leaving the lower third of the image clean and uncluttered. "+PROD),
}
tasks={}
for k,(imgs,p) in shots.items():
    body={"model":"gemini-nano-banana-2.1","size":"9:16","n":1,"image_urls":imgs,"prompt":p}
    r=subprocess.run(["curl","-s","-m","120","https://api.apimart.ai/v1/images/generations","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: tasks[k]=json.loads(r)["data"][0]["task_id"]
    except Exception: print(k,"submit error",r)
done={}
for _ in range(60):
    for k,t in tasks.items():
        if k in done: continue
        d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}").get("data",{})
        s=d.get("status")
        if s=="completed":
            url=d["result"]["images"][0]["url"][0]
            subprocess.run(["curl","-s","-m","60","-o",f"{W}/out/{k}.png",url]); done[k]=(url,d.get("credits_cost")); print(k,"ok",d.get("credits_cost"),flush=True)
        elif s=="failed": done[k]=None; print(k,"FAILED",json.dumps(d)[:300],flush=True)
    if len(done)==len(tasks): break
    time.sleep(8)
json.dump({"tasks":tasks,"done":done},open(f"{W}/stills2.json","w"),indent=1)
