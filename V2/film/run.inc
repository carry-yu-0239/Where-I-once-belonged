def main():
    if sys.argv[1] == "test":
        noise = init(int(sys.argv[2]))
        for n in sys.argv[3:]:
            start = time.time()
            im = Image.frombytes("RGBA", (W, H), frame(round(float(n) * 24)))
            im.convert("RGB").save("work/test/" + n + ".jpg", quality=94)
            print(n, round(time.time() - start, 3), flush=True)
    elif sys.argv[1] == "render":
        noise = init(1920)
        lo, hi = map(int, sys.argv[2:4])
        dest = "work/parts/" + sys.argv[4] + ".mp4"
        en = [
            "-c:v",
            "h264_nvenc",
            "-preset",
            "p5",
            "-rc",
            "vbr",
            "-cq",
            "16",
            "-b:v",
            "0",
            "-g",
            "48",
            "-bf",
            "3",
            "-spatial_aq",
            "1",
        ]
        cmd = [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgba",
            "-s",
            "1920x1080",
            "-r",
            "24",
            "-i",
            "-",
            "-vf",
            "scale=out_color_matrix=bt709,format=yuv420p",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            *en,
            dest,
        ]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        t0 = time.time()
        for f in range(lo, hi):
            p.stdin.write(frame(f))
            if (f - lo) % 120 == 0:
                print(f, hi, round((f - lo + 1) / (time.time() - t0), 2), "fps", flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError("Encoding failed")
        print("OK", hi - lo, round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
