import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64

def generate_qr(data):
    qr = qrcode.QRCode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black",back_color="white")
    return img


st.title(" Metro Ticket Booking System with QR code + Auto Voice")
stations = ["Ameerpet","Miyapur","LB Nagar","KPHB","JNTU"]
name = st.text_input("Passenger Name")
source = st.selectbox("Source Station",stations)
destination = st.selectbox("Destination Station",stations)
no_tickets = st.number_input("Number of Tickets",min_value=1, value=1)
cab_required = st.selectbox("Cab Required?", ["NO", "YES"])
drop_location = ""

cab_charge = 0
if cab_required == "YES":
    drop_location = st.text_input("Drop Location")
    cab_charge = 100
price_per_ticket=30
metro_amount = no_tickets*price_per_ticket
total_amount = metro_amount + cab_charge

st.info(f" Total Amount:{total_amount}")

if st.button("Book Ticket"):
    if name.strip()=="":
        st.error("Please enter  passenger name.")
    elif source == destination:
        st.errror("Source and Destination cannot be the same")
    elif cab_required == "YES" and drop_location.strip() =="":
        st.error("Please enter drop location")
    else:
         booking_id = str(uuid.uuid4())[:8]
         qr_data =(
             f"BookingID: {booking_id}\n"
             f"Name: {name}\nFrom: {source}\nTo: {destination}\nTickets: {no_tickets}\nCab Required: {'YES' if cab_required == 'YES' else 'N/A'}"
             )
         qr_img = generate_qr(qr_data)
         buf = BytesIO()
         qr_img.save(buf, format="PNG")
         qr_bytes = buf.getvalue()
         st.success("Ticket Booked Succesfully!")
         st.write("### Ticket Details")
         st.write(f"**Bookinf ID:**{booking_id}")
         st.write(f"*Passenger:* {name}")
         st.write(f"*From:* {source}")
         st.write(f"*To:* {destination}")
         st.write(f"*Tickets:* {no_tickets}")
         if cab_required == "YES":
             st.write(" **Cab Booked**")
             st.write(f"**Drop Location:**{drop_location}")
         else:
             st.write(" **Metro Ticket Only**")
             st.write(f"*amount paid:* {total_amount}")
             st.image(qr_bytes,width=250)
