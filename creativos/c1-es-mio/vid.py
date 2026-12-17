import json, subprocess, sys, time
W=sys.argv[1]
urls={k:v[0] for k,v in json.load(open(f"{W}/stills.json"))["done"].items() if v}
END=(" Keep every walkie-talkie's shape, colors and details exactly as in the image; keep the children's faces consistent. "
 "Realistic handheld smartphone video, natural motion. All speech is in Chilean Spanish with natural kids' voices, lips synced. "
 "Natural room ambience only: no music, no subtitles, no on-screen text.")
P={
"c1":"The girl and the boy tug the smartphone back and forth angrily. The girl shouts: \"¡Es mío!\" The boy shouts back: \"¡No, yo lo tenía primero!\"",
"c2":"The kids keep pulling hard, the smartphone almost slips from their hands. An adult woman's voice off-screen shouts firmly: \"¡Ya, basta los dos!\" The kids freeze.",
"c3":"The adult woman's hands set the red gift box down on the rug between the two sulking kids; they slowly turn their heads to look at it, curious. The woman says softly off-screen: \"A ver... ábranlo.\"",
"c4":"The kids pull the pink and the light blue walkie-talkie out of the box, amazed and laughing. The girl exclaims: \"¡Son dos!\" The boy says: \"¡Uno para cada uno!\"",
"c5":"The boy hides behind the door frame and whispers into the light blue walkie-talkie, grinning: \"Agente azul a agente rosa... ¿me escuchas? Cambio.\" On its screen the girl laughs.",
"c6":"The two kids hug next to the Christmas tree, holding up their walkie-talkies toward the camera, laughing, and both say together happily: \"¡Feliz Navidad!\"",
}
tasks={}
for k,p in P.items():
    body={"model":"gemini-omni-1.2-flash","duration":4,"aspect_ratio":"9:16","generate_audio":True,"image_urls":[urls[k]],"prompt":"Animate this exact photo. "+p+END}
    r=subprocess.run(["curl","-s","-m","120","https://api.apimart.ai/v1/videos/generations","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: tasks[k]=json.loads(r)["data"][0]["task_id"]
    except Exception: print(k,"submit error",r)
print(tasks,flush=True)
done={}
for _ in range(100):
    for k,t in tasks.items():
        if k in done: continue
        r=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}")
        d=r.get("data",{}); s=d.get("status")
        if s=="completed":
            u=d["result"]["videos"][0]["url"][0]
            subprocess.run(["curl","-s","-m","120","-o",f"{W}/out/{k}.mp4",u])
            done[k]=(u,d.get("credits_cost")); print(k,"ok",d.get("credits_cost"),flush=True)
        elif s=="failed":
            done[k]=None; print(k,"FAILED",json.dumps(d)[:400],flush=True)
    if len(done)==len(tasks): break
    time.sleep(10)
json.dump({"tasks":tasks,"done":done},open(f"{W}/clips.json","w"),indent=1)
