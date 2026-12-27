import array, concurrent.futures, json, math, pathlib, re, statistics, subprocess, tempfile

def call(*args):
    return subprocess.check_output(args, stderr=subprocess.PIPE)

def scan(pair):
    name, asset = pair
    with tempfile.TemporaryDirectory() as tmp:
        path = str(pathlib.Path(tmp)/'media')
        call('curl','-fsSL','--proto','=https','--proto-redir','=https','--retry','1','--max-time','240','--max-filesize','800000000','-o',path,asset['url'])
        data = json.loads(call('ffprobe','-v','error','-show_format','-show_streams','-of','json',path))
        length = float(data['format']['duration'])
        result = dict(duration=length, kind=asset['kind'])
        if asset['kind']=='song':
            b=call('ffmpeg','-v','error','-i',path,'-vn','-af','lowpass=f=160','-ac','1','-ar','2000','-f','s16le','-')
            pcm=array.array('h',b)
            env=[math.sqrt(sum(x*x for x in pcm[i:i+40])/40) for i in range(0,len(pcm)-39,40)]
            flux=[max(0,b-a) for a,b in zip(env,env[1:])]
            peaks=[]
            for i,x in enumerate(flux):
                w=flux[max(0,i-25):i+26]
                if x>max(40,3*statistics.median(w)) and x==max(flux[max(0,i-6):i+7]):
                    if not peaks or i/50-peaks[-1]>=.2: peaks.append(round((i+1)/50,2))
            result['low_frequency_onset_candidates']=peaks
        else:
            vid=next(s for s in data['streams'] if s['codec_type']=='video')
            result.update(width=vid['width'], height=vid['height'])
            p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',path,'-an','-vf',"fps=4,scale=240:-2,select='gt(scene,0.32)',showinfo",'-f','null','-'],stderr=subprocess.PIPE,text=True,check=True)
            result['visual_change_candidates']=[float(x) for x in re.findall(r'pts_time:([0-9.]+)',p.stderr)]
            if name=='tanjiro-nezuko-daki':
                for t in range(0,int(length),180):
                    call('ffmpeg','-v','error','-ss',str(t),'-i',path,'-an','-vf','fps=1/10,scale=240:-2,tile=6x3','-frames:v','1',f'daki-{t:04}.jpg')
        return result

plan=json.loads(pathlib.Path('RENDER_PLAN.json').read_text())
results={}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    jobs={pool.submit(scan,p):p[0] for p in plan['assets'].items()}
    for job in concurrent.futures.as_completed(jobs):
        key=jobs[job]
        try: results[key]=job.result()
        except Exception as e: results[key]={'error':str(e)}
        print(key, {k:v for k,v in results[key].items() if not isinstance(v,list)},flush=True)
pathlib.Path('SOURCE_TIMING_PROBE.json').write_text(json.dumps(results,indent=2))
