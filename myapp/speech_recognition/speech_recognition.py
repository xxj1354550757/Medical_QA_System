import json
import os

import numpy as np
import pyaudio
from vosk import Model, KaldiRecognizer, SetLogLevel

# 调用音频录入模型
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, "vosk-model-small-cn-0.22")

def SaveWave(model):
    # 设置音频参数
    FORMAT = pyaudio.paInt16    # 音频流的格式
    RATE = 16000                # 采样率，单位Hz（Vosk 推荐使用 16000）
    CHUNK = 1024                # 单位帧
    THRESHOLDNUM = 10           # 静默时间，超过这个个数就保存文件
    THRESHOLD = 500             # 设定停止采集阈值

    audio = pyaudio.PyAudio()
    stream = audio.open(format=FORMAT,
                        channels=1,
                        rate=RATE,
                        input=True,
                        frames_per_buffer=CHUNK)
    frames = []
    print("开始录音...")
    count = 0
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        np_data = np.frombuffer(data, dtype=np.int16)
        frame_energy = np.mean(np.abs(np_data))
        if frame_energy < THRESHOLD:
            count += 1
        else:
            count = 0  # 重置计数器

        if count >= THRESHOLDNUM:
            break

        frames.append(data)
    print("停止录音!")
    stream.stop_stream()
    stream.close()
    audio.terminate()

    rec = KaldiRecognizer(model, RATE)
    rec.SetWords(True)
    str_ret = ""
    for data in frames:
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            if 'text' in result:
                str_ret += result['text']

    result = json.loads(rec.FinalResult())
    if 'text' in result:
        str_ret += result['text']

    str_ret = "".join(str_ret.split())
    return str_ret


if __name__ == "__main__":
    model = Model(model_path)
    SetLogLevel(-1)

    res = SaveWave(model)
    if res:
        print(res)