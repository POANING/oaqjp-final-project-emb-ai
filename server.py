"""Flask server application to detect emotions in text using an external API."""

from flask import Flask, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector", methods=["GET"])
def emotion_analysis():
    """
    Analyze the emotion of the given text passed as a query parameter.

    Returns:
        str: Formatted string of emotion scores and dominant emotion,
             or an error message if the input is invalid.
    """
    text_to_analyze = request.args.get('text', '')

    if not text_to_analyze:
        return "Invalid text! Please try again!", 400

    result = emotion_detector(text_to_analyze)

    if "error" in result:
        return result["error"], 500

    if result.get("dominant_emotion") is None:
        return "Invalid text! Please try again!", 400

    formatted_output = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return formatted_output


if __name__ == "__main__":
    app.run(debug=True, port=5000)
