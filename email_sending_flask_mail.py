from flask import Flask,jsonify, request
from flask_mail import Mail,Message
from creds import EMAIL, PASSWORD
import random
import re


app = Flask(__name__)
##################### FLASK MAIL CONFIGURATION #####################
app.config["MAIL_SERVER"]="smtp.gmail.com"
app.config["MAIL_PORT"] = 465
app.config["MAIL_USERNAME"] = EMAIL
app.config["MAIL_PASSWORD"] = PASSWORD
app.config["MAIL_USE_TLS"] = False
app.config["MAIL_USE_SSL"] = True
mail=Mail(app)



def extract_numbers_and_unit(s):
    match = re.match(r'(\d+\.\d+|\d+)([A-Za-z$€£₵]+)', s)
    if match:
        number = match.group(1)
        unit = match.group(2)
        return number, unit
    else:
        return None, None


def extract_first_word_at_end(s):
    # Match the last group of words at the end of the string
    match = re.search(r'(\w+(?:\s+\w+)*)\s*$', s)
    if match:
        # Split the matched group and return the first word
        return match.group(1).split()[0]
    return None



def send_mail(name,order_id,sender_email, html_template,subtotal, total,shipping,title,start_date, end_date):
    msg = Message(f"A new message from {name}",sender=EMAIL,recipients=[sender_email])
    msg.html = f"""
    <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <table style="border-collapse: collapse; width: 100%; height: 38.5px; border-width: 1px; background-color: rgb(15, 5, 103);" border="1"><colgroup><col style="width: 99.9361%;"></colgroup>
        <tbody>
        <tr style="height: 38.5px;">
        <td style="height: 38.5px; text-align: center;"><span style="color: rgb(255, 255, 255);">{title}</span></td>

        </tr>
        </tbody>
        </table>
        <p>Hello {name},</p>
        <p>Thank you for your order</p>
        <div>&nbsp;</div>
        <div>&nbsp;</div>
        <div>&nbsp;</div>
        <table style="height: 146px;" border="0" width="100%" cellspacing="0" cellpadding="0">
        <tbody>
        <tr style="height: 146px;">
        <td style="height: 146px;">
        <p>Your order #{order_id} has been waiting for approval.</p>
        <div>&nbsp;</div>
        <p><span style="font-size: 24pt; font-family: 'arial black', sans-serif; background-color: white; color: black;">Order Details:</span></p>
        </td>
        </tr>
        </tbody>
        </table>
        <!-- Product Data Rendering -->
        <div>&nbsp;</div>
        <table id='products_table' style="width:100%; border-collapse: collapse">

        <thead>
            <tr>
            <th style="font-weight: bold;border: 1px solid #dddddd;padding: 8px;text-align: left;">Name</th>
            <th style="font-weight: bold;border: 1px solid #dddddd;padding: 8px;text-align: left;">Image</th>
            <th style="font-weight: bold;border: 1px solid #dddddd;padding: 8px;text-align: left;">Price</th>
            <th style="font-weight: bold;border: 1px solid #dddddd;padding: 8px;text-align: left;">Quantity</th>
            </tr>

        </thead>

        <tbody>
        {html_template}

        </tbody>

        <tfoot>
            <tr>
                <th colspan="2" style="font-weight: bolder;border: 1px solid #dddddd;padding: 8px;text-align: left;">Subtotal</th>
                <td colspan="2" style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{subtotal}</th>
            </tr>

            <tr>
                <th colspan="2" style="font-weight: bolder;border: 1px solid #dddddd;padding: 8px;text-align: left;">Pickup Location</td>
                <td colspan="2" style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{shipping}</td>
            </tr>

            <tr>
                <th colspan="2" style="font-weight: bolder;border: 1px solid #dddddd;padding: 8px;text-align: left;">Total</td>
                <td colspan="2" style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{total}</td>
            </tr>


            <tr>
                <th colspan="2" style="font-weight: bolder;border: 1px solid #dddddd;padding: 8px;text-align: left;">Start Date</td>
                <td colspan="2" style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{start_date}</td>
            </tr>


            <tr>
                <th colspan="2" style="font-weight: bolder;border: 1px solid #dddddd;padding: 8px;text-align: left;">Return Date</td>
                <td colspan="2" style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{end_date}</td>
            </tr>

        </tfoot>
        </table>

        <div>&nbsp;</div>

        <!-- Other HTML content... -->
        <table style="height: 50.5px; border-collapse: collapse; width: 100%; border-spacing: 0px; background-color: rgb(15, 5, 103);" border="1" width="100%" cellspacing="0" cellpadding="0">
        <tbody>
        <tr style="height: 50.5px;">
        <td style="height: 50.5px;">
        <p align="center"><span style="color: rgb(236, 240, 241);"><a style="color: rgb(236, 240, 241);" href="https://mail.google.com/mail/u/0/#m_1932967016023610416_">Privacy Policy</a> | <a style="color: rgb(236, 240, 241);" href="https://mail.google.com/mail/u/0/#m_1932967016023610416_">Help Center</a></span></p>
        </td>
        </tr>
        </tbody>
        </table>
</body>
</html>

    """
    mail.send(msg)


@app.route('/post', methods=['GET','POST'])
def home():
    if request.method == 'POST':

        html_template = ""
        # get the name,order_id, products
        name = request.json['name']
        order_id = request.json['order_id']
        sender_email = request.json['sender_email']
        products = request.json['products']
        shipping = request.json['shipping']
        brunch = request.json['brunch']
        start_date = request.json['start_date']
        end_date = request.json['end_date']

        # Parse the dates 2023-03-2 to 2-03-2023
        start_date = start_date.split('-')[2] + "/" + start_date.split('-')[1]+ "/" + start_date.split('-')[0]


        end_date = end_date.split('-')[2] + "/" + end_date.split('-')[1]+ "/" + end_date.split('-')[0]
        

        # brunch_second = extract_first_word_at_end(shipping)

        title = "Amcrentals" + brunch


        ########## Calculation Variables
        subtotal = 0
        total = 0
        unit = None

        for product in products:
            quantity = int(product['quantity'])
            print("Price", product['price'])

            price, unit = extract_numbers_and_unit(product['price'])
            print(price, unit)
            price = float(price)

            # Calculate the subtotal
            subtotal += quantity * price


            temp = f"""<tr>
                        <td style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{product['name']}</td>
                        <td style="border: 1px solid #dddddd;padding: 8px;text-align: left;"><img src="{product['image']}" style="width:100px; height:100px;"/></td>
                        <td style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{product['price']}</td>
                        <td style="border: 1px solid #dddddd;padding: 8px;text-align: left;">{product['quantity']}</td>
                        </tr>"""

            html_template+= temp

        subtotal = str(subtotal) + f" {unit}"
        total = subtotal

        try:
            send_mail(name,order_id,sender_email,html_template,subtotal, total, shipping,title, start_date,end_date)

            return jsonify(
                {"name":name,"order_id":order_id,"sender_email":sender_email,"products":products, "subtotal":subtotal, "shipping":shipping,
                "title":title}
                )

        except Exception as e:
            return jsonify({'error':f"Exception occured in sending mail\n{str(e)}"})


    return jsonify("Method Not Allowed"), 405



if __name__ == '__main__':
    app.run(debug=True)
