from flask import Flask, render_template, request, redirect

app = Flask(__name__)

items = []

@app.route('/')
def index():
    search_query = request.args.get('search_query', '')
    filtered_items = [item for item in items if search_query.lower() in item.lower()]
    return render_template('index.html', items=items, search_query=search_query, filtered_items=filtered_items)


@app.route('/add_item', methods=['POST'])
def add_item():
    item = request.form['item']
    items.append(item)
    return redirect("/")

@app.route('/item/<item_name>')
def item_details(item_name):
    return render_template('item.html', item=item_name, price = "$4", tolerance = "3mm", temperature = "200F", link = "https://store.makerbot.com/3d-printers-materials/replicator-spools/pla-large?utm_source=google&utm_medium=cpc&utm_campaign=FS_Performance-Max_EDU-Printers_Remarketing&term=&gclid=Cj0KCQjw7PCjBhDwARIsANo7CglAQSDamC0nxZcEONbP-899hTuvvH_lNlxs9XEPV0riWEd3MJj2TT0aAkn2EALw_wcB", image_url = "https://store.makerbot.com/media/catalog/product/cache/75b2125818f23adb3f72d90831c39808/q/1/q1_2022_-_pla_fillament_colors.jpg")

if __name__ == '__main__':
    app.run(debug=True)