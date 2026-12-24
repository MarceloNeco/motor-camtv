import sys,os,json,time,numpy as np,cv2,mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
modelo,saida=sys.argv[1],sys.argv[2]
for v in sys.argv[3:]:
    nome=os.path.basename(v)[:-4]; alvo=f'{saida}/{nome}.npz'
    if os.path.exists(alvo): continue
    opt=vision.PoseLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path=modelo),running_mode=vision.RunningMode.VIDEO,num_poses=1)
    det=vision.PoseLandmarker.create_from_options(opt); cap=cv2.VideoCapture(v); fps=cap.get(cv2.CAP_PROP_FPS) or 30
    L=[];W=[];T=[];i=0;t0=time.time()
    while True:
        ok,fr=cap.read(); fr=cv2.rotate(fr,cv2.ROTATE_90_CLOCKWISE) if ok else fr
        if not ok: break
        r=det.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)),int(i*1000/fps))
        if r.pose_landmarks:
            L.append([[p.x,p.y,p.z,p.visibility] for p in r.pose_landmarks[0]]); W.append([[p.x,p.y,p.z] for p in r.pose_world_landmarks[0]])
        else: L.append([[np.nan]*4]*33); W.append([[np.nan]*3]*33)
        i+=1
    det.close(); cap.release()
    np.savez_compressed(alvo,l=np.array(L,dtype=np.float32),w=np.array(W,dtype=np.float32),fps=fps,ms=(time.time()-t0)*1000/max(i,1))
    print(nome,i,'quadros',round((time.time()-t0)*1000/max(i,1),1),'ms/quadro',flush=True)
