import os

from django.http import JsonResponse
from vosk import Model

from myapp.speech_recognition.speech_recognition import SaveWave

# 初始化模型
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, "../speech_recognition/vosk-model-small-cn-0.22")
model = Model(model_path)

def voice_input(request):
    if request.method == 'POST':
        try:
            result = SaveWave(model)
            return JsonResponse({'success': True, 'message': result})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    return JsonResponse({'success': False, 'message': 'Only POST requests are allowed'})