import requests
import json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myinput = { "raw_document": { "text": text_to_analyze } }

    response = requests.post(url, headers=headers, json=myinput)
    print("Raw API response:", response.text)

    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    if response.status_code != 200:
        return {"error": f"Request failed with status code {response.status_code}"}

    response_dict = json.loads(response.text)

    emotions = response_dict['emotionPredictions'][0]['emotion']

    result = {
        'anger': emotions.get('anger', 0),
        'disgust': emotions.get('disgust', 0),
        'fear': emotions.get('fear', 0),
        'joy': emotions.get('joy', 0),
        'sadness': emotions.get('sadness', 0)
    }

    result['dominant_emotion'] = max(result, key=result.get)

    return result
