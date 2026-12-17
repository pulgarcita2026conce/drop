import json, subprocess, sys, time
W=sys.argv[1]
U={k:v[0] for k,v in json.load(open(f"{W}/stills.json"))["done"].items()}
U.update({k:v[0] for k,v in json.load(open(f"{W}/stills2.json"))["done"].items()})
END=(" Keep every walkie-talkie's shape, colors and details exactly as in the image; keep faces consistent. "
 "Realistic handheld smartphone video, natural motion. All speech in Chilean Spanish, lips synced, and the line must be fully finished before the clip ends. "
 "Natural ambience only: no music, no subtitles, no on-screen text.")
P={
"c5b":(4,"The boy hides behind the door frame and right away whispers into the light blue walkie-talkie, grinning: \"¿Me escuchas? Cambio.\" Then he waits silently, smiling, listening. On its screen the girl smiles, silent."),
"c7":(4,"The girl in the sunny backyard presses the button of the pink walkie-talkie and immediately answers loudly and clearly, with a big confident smile: \"¡Fuerte y claro! Cambio.\" Then she laughs."),
"c8":(4,"The mother leans on the doorway watching her children play; she smiles wider, tilts her head tenderly and lets out a soft happy laugh, eyes shining. No words."),
"c9":(8,"Slow gentle push-in toward the two walkie-talkies on the table, Christmas tree lights twinkling. A warm, enthusiastic Chilean female narrator voice-over says clearly at a natural pace: \"Dos walkie-talkies con cámara, a solo treinta y seis mil novecientos noventa. ¡Aprovecha y compra ahora!\""),
}
tasks={}
for k,(dur,p) in P.items():
    src="c5" if k=="c5b" else k
    body={"model":"gemini-omni-1.2-flash","duration":dur,"aspect_ratio":"9:16","generate_audio":True,"image_urls":[U[src]],"prompt":"Animate this exact photo. "+p+END}
    r=subprocess.run(["curl","-s","-m","120","https://api.apimart.ai/v1/videos/generations","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: tasks[k]=json.loads(r)["data"][0]["task_id"]
    except Exception: print(k,"submit error",r,flush=True)
print(tasks,flush=True)
done={}
for _ in range(100):
    for k,t in tasks.items():
        if k in done: continue
        d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}").get("data",{})
        s=d.get("status")
        if s=="completed":
            u=d["result"]["videos"][0]["url"][0]
            subprocess.run(["curl","-s","-m","120","-o",f"{W}/out/{k}.mp4",u]); done[k]=(u,d.get("credits_cost")); print(k,"ok",d.get("credits_cost"),flush=True)
        elif s=="failed": done[k]=None; print(k,"FAILED",json.dumps(d)[:300],flush=True)
    if len(done)==len(tasks): break
    time.sleep(10)
json.dump({"tasks":tasks,"done":done},open(f"{W}/clips2.json","w"),indent=1)
