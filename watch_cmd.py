#!/usr/bin/env python3
"""watch_cmd - Run a command repeatedly and show output."""
import sys,os,time,subprocess
def watch(cmd,interval=2,diff=False):
    prev=None
    while True:
        os.system("clear" if os.name!="nt" else "cls")
        now=time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"Every {interval}s: {cmd}    {now}\n")
        try:
            result=subprocess.run(cmd,shell=True,capture_output=True,text=True,timeout=interval)
            output=result.stdout
            if diff and prev is not None:
                old=set(prev.split("\n"));new=set(output.split("\n"))
                for line in output.split("\n"):
                    if line not in old:print(f"\033[32m{line}\033[0m")
                    else:print(line)
            else:print(output,end="")
            if result.stderr:print(result.stderr,end="",file=sys.stderr)
            prev=output
        except subprocess.TimeoutExpired:print("[timeout]")
        except KeyboardInterrupt:break
        time.sleep(interval)
if __name__=="__main__":
    if len(sys.argv)<2:print("Usage: watch_cmd.py <command> [-n interval] [--diff]");sys.exit(1)
    interval=2;diff=False;args=[]
    i=1
    while i<len(sys.argv):
        if sys.argv[i]=="-n":interval=float(sys.argv[i+1]);i+=2
        elif sys.argv[i]=="--diff":diff=True;i+=1
        else:args.append(sys.argv[i]);i+=1
    watch(" ".join(args),interval,diff)
