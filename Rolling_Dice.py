import random
import time
import streamlit as st

st.title("Real Rolling Dice App!!!")

# Dice image
dice_images = {
    1: "https://upload.wikimedia.org/wikipedia/commons/1/1b/Dice-1-b.svg",
    2: "https://upload.wikimedia.org/wikipedia/commons/5/5f/Dice-2-b.svg",
    3: "https://upload.wikimedia.org/wikipedia/commons/b/b1/Dice-3-b.svg",
    4: "https://upload.wikimedia.org/wikipedia/commons/f/fd/Dice-4-b.svg",
    5: "https://upload.wikimedia.org/wikipedia/commons/0/08/Dice-5-b.svg",
    6: "https://upload.wikimedia.org/wikipedia/commons/2/26/Dice-6-b.svg",
}

# placeholder
dice_placeholder = st.empty()

# css animation
st.markdown("""
<style>
@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(720deg); }
}
.spin {
    animation: spin 0.5s linear infinite;
    background: white;
    padding: 8px;
    border-radius: 12px;
}
.dice-final {
    background: white;
    padding: 8px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

if st.button("Roll the Dice"):
    # Animation
    for i in range(6):
        num = random.randint(1, 6)
        dice_placeholder.markdown(
            f'<img src="{dice_images[num]}" width="120" class="spin">',
            unsafe_allow_html=True,
        )
        time.sleep(0.15)

    # Final Result
    final = random.randint(1, 6)
    dice_placeholder.markdown(
        f'<img src="{dice_images[final]}" width="120" class="dice-final">',
        unsafe_allow_html=True,
    )

    st.success(f"You got: {final}")



    