from flask import Flask,render_template,jsonify,request
from bs4 import BeautifulSoup as bs4
from urllib.request import urlopen as uReq
import requests
import ssl
ssl._create_default_https_context = ssl._create_unverified_context


app = Flask(__name__)
@app.route('/',methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/retrive',methods=['POST','GET'])
def retrive():
    if request.method == 'POST':
        SearchString = request.form['content'].replace(" ","")
        flipkart_url = "https://www.flipkart.com/search?q=" + SearchString
        uClient = uReq(flipkart_url)
        flipkartPage = uClient.read()
        flipkart_html=bs4(flipkartPage,'html.parser')
        click=flipkart_html.find_all('div',{'class':"cPHDOP col-12-12"})
        del click[0:2]
        product_url="https://www.flipkart.com"+click[0].div.div.a['href']
        product_link=requests.get(product_url)
        product_html=bs4(product_link.text,'html.parser')
        comment_boxes=product_html.find_all('div',{'class':"RcXBOT"})
        l=[]
        for comment in comment_boxes[0:10] :
            name=comment.div.div.find_all('p',{"class":"_2NsDsF AwS1CA"})[0].text
            rating=comment.div.div.div.div.text
            header=comment.div.div.div.find_all('p',{"class":"z9E0IG"})[0].text
            commentg=comment.div.div.find_all("div",{"class":""})[0].text
            mydict={"Product":SearchString,"name":name,"rating":rating,"header":header,"comment":commentg}
            l.append(mydict)
        return render_template('result.html',reviews=l)
if __name__=="__main__":
    app.run(host="127.0.0.1",port=8000)