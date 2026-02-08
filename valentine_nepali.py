import streamlit as st

st.set_page_config(page_title="Valentine Proposal 💌", page_icon="❤️")

st.markdown("<h1 style='text-align: center; color: red;'>💖 Will You Be My Valentine? 💖</h1>", unsafe_allow_html=True)

name = st.text_input("तिम्रो नाम लेख्नुहोस्:")
if name:
    st.markdown(f"<h2 style='color: pink;'>प्रिय {name},</h2>", unsafe_allow_html=True)
    st.write("यो Valentine's Day मा म तिमीलाई एउटा प्रश्न सोध्न चाहन्छु... 🌹")

    choice = st.radio("तिम्रो जवाफ:", ["Yes 💕", "No 😢", "Maybe 🤔"])

    if choice == "Yes 💕":
        st.balloons()
        st.success("🎉 Wah! तिमीले YES भन्यौ! मेरो हृदय खुशीले नाचिरहेको छ 💃🕺")
        st.markdown("<h2 style='text-align: center; color: red;'>सधैं तिम्रो 💞</h2>", unsafe_allow_html=True)
        st.image(
            "https://cdn.pixabay.com/photo/2017/01/31/20/14/valentines-day-2025310_1280.png",
            caption="तिम्रो लागि गुलाबको गुच्छा 🌹",
            use_container_width=True
        )
        # Add Nepali song (YouTube embed)
        st.video("https://www.youtube.com/watch?v=Jk7n3z6r3Xk")  # Example: "Timro Mero Saath" or any romantic Nepali song
    elif choice == "No 😢":
        st.error("😢 तिमीले 'No' भन्यौ... तर मेरो माया र सम्मान सधैं रहनेछ।")
    else:
        st.info("🤔 'Maybe' भनेको अझै आशा बाँकी छ... र आशा नै सबैभन्दा romantic कुरा हो 🌸")
