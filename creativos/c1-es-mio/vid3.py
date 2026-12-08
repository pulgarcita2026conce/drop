import json, subprocess, sys, time
W=sys.argv[1]
U={k:v[0] for k,v in json.load(open(f"{W}/stills.json"))["done"].items()}
U.update({k:v[0] for k,v in json.load(open(f"{W}/stills2.json"))["done"].items()})
END=(" Keep the walkie-talkie's shape, colors and details exactly as in the image; keep faces consistent. "
 "Realistic smartphone family video, natural motion. Speech in Chilean Spanish, lips synced, the line fully finished before the clip ends. "
 "Natural ambience only: no music, no subtitles, no on-screen text.")
P={
"c5b":("c5","A cheerful boy playing a family walkie-talkie game at home on Christmas. He happily speaks into the light blue walkie-talkie right away, smiling: \"¿Me escuchas? Cambio.\" Then he smiles and waits, listening. On its screen his sister smiles."),
"c7":("c7","A cheerful girl playing a family walkie-talkie game in the sunny backyard. She presses the button of the pink walkie-talkie and right away answers loudly and clearly with a big confident smile: \"¡Fuerte y claro! Cambio.\" Then she laughs."),
}
tasks={}
for k,(src,p) in P.items():
    body={"model":"gemini-omni-1.2-flash","duration":4,"aspect_ratio":"9:16","generate_audio":True,"image_urls":[U[src]],"prompt":"Animate this exact photo. "+p+END}
    r=subprocess.run(["curl","-s","-m","120","https://api.apimart.ai/v1/videos/generations","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: tasks[k]=json.loads(r)["data"][0]["task_id"]
    except Exception: print(k,"submit error",r,flush=True)
print(tasks,flush=True)
done={}
for _ in range(60):
    for k,t in tasks.items():
        if k in done: continue
        d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}").get("data",{})
        s=d.get("status")
        if s=="completed":
            u=d["result"]["videos"][0]["url"][0]
            subprocess.run(["curl","-s","-m","120","-o",f"{W}/out/{k}.mp4",u]); done[k]=(u,d.get("credits_cost")); print(k,"ok",d.get("credits_cost"),flush=True)
        elif s=="failed": done[k]=None; print(k,"FAILED",json.dumps(d.get("error"))[:300],flush=True)
    if len(done)==len(tasks): break
    time.sleep(10)
print("END",flush=True)
