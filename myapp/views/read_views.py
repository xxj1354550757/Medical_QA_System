import json
import os

import pyttsx3
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from myapp.models.user import User


@csrf_exempt
@require_POST
def read_message(request):
    try:
        data = request.body.decode('utf-8')
        message = json.loads(data)['message']

        account = request.session.get('account')
        user = User.objects.get(account=account)
        voice_speed = request.session.get('voice_speed', 'normal')
        volume = request.session.get('volume', 'normal')
        # 初始化语音引擎
        engine = pyttsx3.init()
        if voice_speed == 'normal':
            engine.setProperty('rate', 200)  # 正常语速
        elif voice_speed == 'slow':
            engine.setProperty('rate', 150)  # 慢速语速

        if volume == 'normal':
            engine.setProperty('volume', 1)  # 正常语速
        elif volume == 'quiet':
            engine.setProperty('volume', 0.5)  # 慢速语速
        # 设置语音文件保存路径
        audio_file_path = os.path.join(settings.MEDIA_ROOT, 'temp_audio.mp3')

        # 删除旧的音频文件（如果存在）
        if os.path.exists(audio_file_path):
            os.remove(audio_file_path)

        # 生成语音文件
        engine.save_to_file(message, audio_file_path)
        engine.runAndWait()

        # 构建响应数据
        audio_url = request.build_absolute_uri(os.path.join(settings.MEDIA_URL, 'temp_audio.mp3'))
        return JsonResponse({'success': True, 'audio_url': audio_url})

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})