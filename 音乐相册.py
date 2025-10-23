import streamlit as st
st.set_page_config(page_title='动物相册',page_icon='🐶')
st.subheader("展示多张照片")
images=[
    {'url':'https://image.petmd.com/files/styles/863x625/public/CANS_dogsmiling_379727605.jpg?w=1920&q=75','parm': '狗'},
    
    {'url': 'https://res.cloudinary.com/dk-find-out/image/upload/q_70,c_pad,w_1200,h_630,f_auto/MA_00892157_dvst7r.jpg','parm': '小金鱼'},
    
    {'url': 'https://eskipaper.com/images/bears-14.jpg','parm': '熊'}   
]

if 'ind'not in st.session_state:
    st.session_state['ind']=0
    
def nextImg():
    st.session_state['ind']=(st.session_state['ind']+1)% len(images)
st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])

c1,c2=st.columns(2)

with c1:
    st.button('上一张',on_click=nextImg,use_container_width=True)


with c2:
    st.button('下一张',on_click=nextImg,use_container_width=True)    

