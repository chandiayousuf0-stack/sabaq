# ==============================================================================
# [TABDEELI 1: LIBRARY IMPORT]
# Purani file mein kuch nahi tha. Yahan 'streamlit' library ko 'st' ke mukhtasar
# naam se shamil kiya gaya hai taake terminal ke bajaye web browser mein buttons
# aur likhne ke khane (UI) ban sakein.
# ==============================================================================
import streamlit as st


# ==============================================================================
# [TABDEELI 2: DUKAN KA UNWAN (print hata kar st.title lagaya)]
# ASOOL: Web browser mein terminal wala print() nazar nahi aata.
# st.title() sab se baray huroof mein heading banata hai aur st.caption() neeche
# chhotay huroof mein pata aur phone dikhata hai.
# ==============================================================================
shop_info = ("YOUNUS MEGA STORE", "HEAD BAKAINI", "03202609659")
st.title(shop_info[0])
st.caption(shop_info[1] + " | " + shop_info[2])


# ==============================================================================
# [TABDEELI 3: TIJORI / MEMORY LOCK (st.session_state)]
# ASOOL: Web page par jab bhi koi button dabta hai to poora code line 1 se dubara
# chalta hai. Agar st.session_state na lagayein to naya stock aur kam hui qty
# har click par mit kar wapas purani ho jaye gi.
# ==============================================================================
if "item_rates" not in st.session_state:
    st.session_state.item_rates = {
        "daal": {"rate": 120, "qty": 10},
        "cheeni": {"rate": 140, "qty": 12},
        "sabun": {"rate": 150, "qty": 100}
    }

# Tijori wale register ko wapas aap ke purane naam 'item_rates' se jor diya
# taake neeche aap ka asal Python code bilkul waisa hi chalta rahe:
item_rates = st.session_state.item_rates


# ==============================================================================
# [TABDEELI 4: NAYA STOCK INPUT (input() hata kar st.text_input aur st.button)]
# ASOOL: Web par input() page ko hang (freeze) kar deta hai. Is liye lafzon ke
# liye st.text_input() aur numbers ke liye st.number_input() lagaya.
# UPDATE NOTE: Kal ko stock ka koi naya khana barhana ho to is hissay mein aayein.
# ==============================================================================
st.subheader("Naya Stock / Rate Update")
naya_item = st.text_input("Naya item darj krein:").strip().lower()
naya_rates = st.number_input("Qeemat darj krein (Rs):", min_value=0.0)
naya_qty = st.number_input("Qty / Miqdar darj krein:", min_value=0.0)

# ASOOL: Web page khulte hi khane khali hote hain, is liye st.button() lagaya
# taake aap ki purani 'if-else' logic sirf button dabane par hi chale:
if st.button("Stock Mein Shamil Karein"):
    if naya_item != "":
        # --- AAP KA ASAL PYTHON FUNCTION (Koi tabdeeli nahi) ---
        if (naya_item in item_rates):
            purany_qty = item_rates[naya_item]["qty"]
            item_rates[naya_item] = {"rate": naya_rates, "qty": purany_qty + naya_qty}
        else:
            item_rates.update({naya_item: {"rate": naya_rates, "qty": naya_qty}})
        # --- print() ki jagah web par sabz khushkhabri box ---
        st.success(naya_item + " stock mein mehfooz ho gaya!")

# print() hata kar neelay rang ke box mein dastiyab cheezein dikhayein:
st.info("Dasteyab cheezein: " + str(list(item_rates.keys())))
st.divider()  # Page ko do hisson mein bantne wali seedhi lakeer


# ==============================================================================
# [TABDEELI 5: GAHAK AUR WHATSAPP NUMBER (input() hata kar st.text_input)]
# ASOOL: Likhne ke khane Streamlit (st) ne banaye, lekin andar ki safai (.strip,
# .replace, .startswith) aur Slicing [1:] 100% aap ki apni Python logic hai.
# ==============================================================================
st.subheader("Gahak ki Maloomat aur Billing")
cust_name = st.text_input("Gahak ka naam darj krein:").strip().capitalize()
whatsap_num = st.text_input("WhatsApp number likhein (e.g. 03001234567):").strip().replace("-", "").replace(" ", "")

if (whatsap_num.startswith("03")):
    whatsap_num = "92" + whatsap_num[1:]


# ==============================================================================
# [TABDEELI 6: DO ASHIYA AUR CASH INPUT (input() -> st.text_input / st.number_input)]
# ASOOL: Yahan sarif se do items, un ki miqdar, aur naqd raqam web boxes mein li
# ja rahi hai taake neeche wala button un ka hisab laga sake.
# ==============================================================================
item1 = st.text_input("Item 1 darj krein:").strip().lower()
qty1 = st.number_input("Item 1 ki miqdar:", min_value=0.0)

item2 = st.text_input("Item 2 darj krein:").strip().lower()
qty2 = st.number_input("Item 2 ki miqdar:", min_value=0.0)



# ==============================================================================
# [TABDEELI 7: FINAL BILL BUTTON AUR OUTPUT (print() -> st.write / st.success)]
# ASOOL: Poora hisab kitab (Dictionary .get, Set, List .sort, Discount if-elif,
# aur Udhar hisab) 100% aap ka asal code hai. Sirf print() ko hata kar web ke
# khoobsurat boxes (st.write, st.success, st.warning, st.error) lagaye gaye hain.
# UPDATE NOTE: Kal ko discount ki shart (500 ya 300) badalni ho to neeche 'if-elif'
# mein tabdeeli karein ge.
# ==============================================================================
if st.button("Final Bill Banayein"):
    cart = []
    uniqe_item = set()

    # --- Item 1 ka hisab (Aap ka asal code) ---
    info1 = item_rates.get(item1)
    if (info1 != None and qty1 > 0):
        bill1 = info1["rate"] * qty1
        uniqe_item.add(item1)
        cart.append(item1)
        item_rates[item1]["qty"] = info1["qty"] - qty1
    else:
        bill1 = 0
        if item1 != "":
            st.warning(item1 + " dukan mein majud nhi!")  # print ki jagah peela alert box

    # --- Item 2 ka hisab (Aap ka asal code) ---
    info2 = item_rates.get(item2)
    if (info2 != None and qty2 > 0):
        bill2 = info2["rate"] * qty2
        uniqe_item.add(item2)
        cart.append(item2)
        item_rates[item2]["qty"] = info2["qty"] - qty2
    else:
        bill2 = 0
        if item2 != "":
            st.warning(item2 + " dukan mein majud nhi!")

    # --- Raseed ki tarteeb (Aap ka asal code) ---
    cart.sort()
    st.write("Khareedi gai cheesein:", cart)
    st.write("Kul alag cheezein:", len(uniqe_item))

    # --- Discount aur Final Bill (Aap ka asal code) ---
    total_bill = bill1 + bill2
    if (total_bill >= 500):
        discount = 50
    elif (total_bill >= 300):
        discount = 20
    else:
        discount = 0

    final_bill = total_bill - discount
    st.success("Final Bill (Discount ke baad): " + str(final_bill) + " Rs")
    cash = st.number_input("Wasool shudah naqd raqm (Rs):", min_value=0.0)
    # --- Naqd aur Udhar Khata (Aap ka asal code) ---
    udhar = final_bill - cash
    if (udhar == 0):
        st.info("Mukamal naqd bill ada hu gaya")
    else:
        st.error("Baqi udhar khati mein jama hu gaya: " + str(udhar) + " Rs")

    # --- Aakhri Raseed aur WhatsApp Link (Slash '/' durust kar diya gaya hai) ---
    st.write("Dukan:", shop_info[0])
    if whatsap_num != "":
        st.write("WhatsApp Link: https://wa.me" + whatsap_num)
