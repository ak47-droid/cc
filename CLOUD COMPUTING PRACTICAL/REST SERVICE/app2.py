from flask import Flask,request,jsonify,Response
import xml.etree.ElementTree as ET
app=Flask("Book App")
books=[{"id":1,"title":"cc","author":"cc"},{"id":2,"title":"db","author":"db"},{"id":3,"title":"os","author":"os"}]

@app.route("/books",methods=["GET"])
def get_books():
    if len(books)!=0:
        return jsonify({"Result":books})
    return jsonify({"message":"No books found"}),404

@app.route('/all_books',methods=["GET"])
def all_books():
    root=ET.Element("books")
    for book in books:
        book_element=ET.SubElement(root,"book")
        ET.SubElement(book_element,"id").text=str(book["id"])
        ET.SubElement(book_element,"title").text=book["title"]
        ET.SubElement(book_element,"author").text=book["author"]
    xml_string=ET.tostring(root,encoding="unicode")
    return Response(xml_string,mimetype="application/xml")

@app.route("/book/<int:book_id>",methods=["GET"])
def get_book(book_id):
    book=next((b for b in books if b["id"]==book_id),None)
    if book:
       return jsonify(book)
    else:
        return jsonify({"message":"Book not found"}),404

@app.route("/book/edit/<int:book_id>",methods=["PUT"])
def edit_book(book_id):
    data=request.get_json()
    book=next((b for b in books if b["id"]==book_id),None)
    if book:
       data =request.get_json()
       book.update(data)
       return jsonify(book)
    else:
        return jsonify({"message":"Book not found"}),404

@app.route("/books/add",methods=["POST"])
def add_book():
    data=request.get_json()
    new_book={"id":len(books)+1,"title":data["title"],"author":data["author"]}
    books.append(new_book)
    return jsonify({"message":"Book added successfully"}),201

@app.route("/book/remove/<int:book_id>",methods=["DELETE"])
def remove_book(book_id):
    book=next((b for b in books if b["id"]==book_id),None)
    if book:
        books.remove(book)
        return jsonify({"message":"Book removed successfully"})
    return jsonify({"message":"Book not found"}),404


if __name__=="__main__":
    app.run(debug=True)