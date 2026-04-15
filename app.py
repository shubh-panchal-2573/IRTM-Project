from flask import Flask, render_template, request, jsonify
from trie import Trie

app = Flask(__name__)
trie = Trie()

with open("dataset.txt") as f:
    for word in f:
        trie.insert(word.strip())

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search')
def search():
    query = request.args.get('q')
    results = trie.search_prefix(query)
    return jsonify(results[:5])

if __name__ == "__main__":
    app.run(debug=True)
