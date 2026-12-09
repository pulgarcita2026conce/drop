import json, subprocess, sys, time
W=sys.argv[1]
U={k:v[0] for k,v in json.load(open(f"{W}/stills.json"))["done"].items()}
U.update({k:v[0] for k,v in json.load(open(f"{W}/stills2.json"))["done"].items()})
def run(path,body,key):
    r=subprocess.run(["curl","-s","-m","120",f"https://api.apimart.ai/v1/{path}","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    t=json.loads(r)["data"][0]["task_id"]
    for _ in range(60):
        time.sleep(8)
        d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}").get("data",{})
        if d.get("status")=="completed":
            res=d["result"]; u=(res.get("images") or res.get("videos"))[0]["url"][0]; print(key,"ok",d.get("credits_cost"),flush=True); return u
        if d.get("status")=="failed": print(key,"FAILED",d.get("error"),flush=True); sys.exit(1)
    print(key,"TIMEOUT",t); sys.exit(1)
img=run("images/generations",{"model":"gemini-nano-banana-2.1","size":"9:16","n":1,"image_urls":[U["c8"]],"prompt":
 "Vertical 9:16 smartphone UGC photo, realistic, warm late-afternoon summer light. The same mother as in the reference image (Latina woman about 35, dark hair in a low ponytail, beige knit sweater) stands inside the house at an open glass patio door, a mug of coffee in her hand, looking out toward the sunny backyard with a tender, happy, proud smile. Through the door, far away and out of focus, two small blurred child figures play in the garden, barely visible. Christmas decorations inside: a garland on the door frame. The mother is the clear protagonist, medium close-up, three-quarter angle. No text, no logos, no watermark."},"c8b_img")
subprocess.run(["curl","-s","-m","60","-o",f"{W}/out/c8b.png",img])
vid=None
for dur in (6,8):
    try:
        vid=run("videos/generations",{"model":"gemini-omni-1.2-flash","duration":dur,"aspect_ratio":"9:16","generate_audio":True,"image_urls":[img],"prompt":
 "Animate this exact photo. The mother at the patio door hears her children laughing and playing outside in the distance. She smiles tenderly, glances down and back out, and says softly to herself in Chilean Spanish, lips synced: \"Se nota que están felices... ¡qué bueno que acerté con el regalo!\" The line is fully finished before the clip ends. Distant children's laughter in the background. Keep her face consistent. Realistic handheld smartphone video. No music, no subtitles, no on-screen text."},f"c8b_vid{dur}")
        break
    except (KeyError,IndexError,json.JSONDecodeError) as e: print("dur",dur,"rejected",e,flush=True)
subprocess.run(["curl","-s","-m","120","-o",f"{W}/out/c8b.mp4",vid])
print("END")
