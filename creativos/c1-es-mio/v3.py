import json, subprocess, sys, time
W=sys.argv[1]
U={k:v[0] for k,v in json.load(open(f"{W}/stills2.json"))["done"].items()}
PACK="https://getapib.org/image/9998203228497953-a0b7e77e-7020-4ddc-a7f8-077bce01592e-refs_pack-base.jpg"
def run(path,body,key):
    r=subprocess.run(["curl","-s","-m","120",f"https://api.apimart.ai/v1/{path}","-H","Authorization: Bearer proxy-injected","-H","Content-Type: application/json","-d",json.dumps(body)],capture_output=True,text=True).stdout
    t=json.loads(r)["data"][0]["task_id"]; print(key,t,flush=True)
    for _ in range(70):
        time.sleep(8)
        d=json.loads(subprocess.run(["curl","-s","-m","30",f"https://api.apimart.ai/v1/tasks/{t}","-H","Authorization: Bearer proxy-injected"],capture_output=True,text=True).stdout or "{}").get("data",{})
        if d.get("status")=="completed":
            res=d["result"]; u=(res.get("images") or res.get("videos"))[0]["url"][0]; print(key,"ok",d.get("credits_cost"),flush=True); return u
        if d.get("status")=="failed": print(key,"FAILED",d.get("error"),flush=True); return None
    print(key,"TIMEOUT",flush=True); return None
which=sys.argv[2]
if which=="cta":
    u=run("images/generations",{"model":"gemini-nano-banana-2.1","size":"9:16","n":1,"image_urls":[PACK],"prompt":
     "Vertical 9:16 clean e-commerce product image in exactly the same style as the reference: soft light-blue studio gradient background, soft shadow. The same two walkie-talkies (pastel pink on the left, pastel light blue on the right) standing upright side by side, identical shape, antenna, front camera, side buttons and speaker grille as the reference. IMPORTANT: both screens are turned OFF: plain dark glossy glass screens with a subtle reflection, no photos, no faces, no people, no images on the screens. Products placed in the upper 60% of the frame, the lower 40% of the frame is empty light-blue background. No text, no logos, no watermark."},"cta_img")
    subprocess.run(["curl","-s","-m","60","-o",f"{W}/out/cta.png",u])
else:
    img=run("images/generations",{"model":"gemini-nano-banana-2.1","size":"9:16","n":1,"image_urls":[U["c8b"]],"prompt":
     "Vertical 9:16 smartphone UGC photo, realistic, warm late-afternoon summer light. The same mother as in the reference image (Latina woman about 35, dark hair in a low ponytail, beige knit sweater) stands at the open glass patio door seen FROM BEHIND, her back to the camera, holding a mug, looking out at the sunny backyard where two small blurred children play far away. Christmas garland on the door frame. No text, no logos, no watermark."},"mom_img")
    subprocess.run(["curl","-s","-m","60","-o",f"{W}/out/c8c.png",img])
    v=run("videos/generations",{"model":"gemini-omni-1.2-flash","duration":4,"aspect_ratio":"9:16","generate_audio":True,"image_urls":[img],"prompt":
     "Animate this exact photo. The mother, seen from behind looking at the patio, quickly turns around toward the camera with a satisfied, confident little smile, glances briefly upward as if reflecting, and right away says quickly and lightly in Chilean Spanish, lips synced: \"Un solo regalo... ¡y los dos felices!\" Short and quick, not dramatic. The line is fully finished before the clip ends. Distant children's laughter. Keep her face consistent with a Latina woman about 35. Realistic handheld smartphone video. No music, no subtitles, no on-screen text."},"mom_vid")
    if v: subprocess.run(["curl","-s","-m","120","-o",f"{W}/out/c8c.mp4",v])
print("END",which,flush=True)
