from flask import Flask, render_template, request, redirect, url_for
from models import LibraryManager

app = Flask(__name__)
manager = LibraryManager()

@app.route('/')
def index():
    search_q = request.args.get('search', '')
    if search_q:
        results = [i for i in manager.items if search_q.lower() in i.title.lower()]
    else:
        results = manager.items
    return render_template('index.html', items=results)

@app.route('/add', methods=['POST'])
def add():
    # Matches the '1' and '2' options from your console menu
    t_type = request.form.get('type') # 'physical' or 'ebook'
    title = request.form.get('title')
    author = request.form.get('author')
    extra = request.form.get('extra') # Shelf loc or Format
    manager.add_item(t_type, title, author, extra)
    return redirect(url_for('index'))

@app.route('/borrow/<int:item_id>')
def borrow(item_id):
    for item in manager.items:
        if item.item_id == item_id:
            item.is_borrowed = not item.is_borrowed
            manager.save_data()
            break
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)