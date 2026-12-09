import json, subprocess, sys, time, os
W=os.path.dirname(os.path.abspath(__file__))
H=["-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json"]
def submit(path,body):
    r=subprocess.run(["curl","-s","-m","120",f"https://api.apimart.ai/v1/{path}",*H,"-d",json.dumps(body)],capture_output=True,text=True).stdout
    try: return json.loads(r)["data"][0]["task_id"]
    except Exception: print("submit error",r[:400],flush=True); return None
def wait(tasks,ext,tries=110):
    done={}
    for _ in range(tries):
        for k,t in tasks.items():
            if k in done or not t: continue
            d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}",*H[:2]],capture_output=True,text=True).stdout or "{}").get("data",{})
            s=d.get("status")
            if s=="completed":
                res=d["result"]; u=(res.get("images") or res.get("videos"))[0]["url"][0]
                subprocess.run(["curl","-s","-m","180","-o",f"{W}/out/{k}.{ext}",u]); done[k]=u; print(k,"ok",d.get("credits_cost"),flush=True)
            elif s=="failed": done[k]=None; print(k,"FAILED",json.dumps(d)[:300],flush=True)
        if len(done)>=len([t for t in tasks.values() if t]): break
        time.sleep(8)
    return done
def images(shots):
    tasks={k:submit("images/generations",{"model":"gemini-nano-banana-2.1","size":"9:16","n":1,"image_urls":imgs,"prompt":p}) for k,(imgs,p) in shots.items()}
    print(tasks,flush=True); d=wait(tasks,"png")
    f=f"{W}/urls.json"; U=json.load(open(f)) if os.path.exists(f) else {}
    U.update({k:v for k,v in d.items() if v}); json.dump(U,open(f,"w"),indent=1); return d
def videos(clips):
    U=json.load(open(f"{W}/urls.json"))
    tasks={k:submit("videos/generations",{"model":"gemini-omni-1.2-flash","duration":dur,"aspect_ratio":"9:16","generate_audio":True,"image_urls":[U[src]],"prompt":p}) for k,(src,dur,p) in clips.items()}
    print(tasks,flush=True); return wait(tasks,"mp4")
