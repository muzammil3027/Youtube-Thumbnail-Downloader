from flask import Flask, render_template, request, send_file, redirect
import re
import requests
from io import BytesIO
from flask_babel import Babel, gettext as _, refresh
from flask import session

app = Flask(__name__)
app.secret_key = 'your_secret_key'
babel = Babel(app)



def get_video_id(url):
    # Extract YouTube video ID from URL
    regex = r"(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:[^\/\n\s]+\/\S+\/|(?:v|e(?:mbed)?)\/|\S*?[?&]v=)|youtu\.be\/)([a-zA-Z0-9_-]{11})"
    match = re.search(regex, url)
    return match.group(1) if match else None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/process', methods=['POST'])
def process():
    url = request.form['url']
    video_id = get_video_id(url)
    
    if not video_id:
        return render_template('index.html', error="Invalid YouTube URL")
    
    thumbnail_url = f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"
    return render_template('index.html', thumbnail_url=thumbnail_url, video_id=video_id)

@app.route('/download')
def download():
    video_id = request.args.get('video_id')
    thumbnail_url = f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"
    response = requests.get(thumbnail_url)
    img = BytesIO(response.content)
    return send_file(img, mimetype='image/jpeg', as_attachment=True, download_name=f"{video_id}_thumbnail.jpg")

@app.route('/terms')
def terms():
    return render_template('terms.html')

if __name__ == '__main__':
    app.run(debug=True)