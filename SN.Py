import streamlit as st
import math

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="AASHTO 1993 - Structure Number Calculator", layout="wide")

st.title("🛣️ คำนวณ Structure Number (SN) ตาม AASHTO 1993")
st.markdown("---")

# คำอธิบาย
with st.expander("ℹ️ คำอธิบายเกี่ยวกับ Structure Number (SN)"):
    st.write("""
    **Structure Number (SN)** คือค่าที่แสดงถึงความแข็งแรงโครงสร้างของผิวทางลาดยาง
    
    สูตรการคำนวณ:
    - **SN = a₁D₁ + a₂D₂m₂ + a₃D₃m₃**
    
    โดยที่:
    - a₁, a₂, a₃ = ค่าสัมประสิทธิ์ชั้นโครงสร้าง (layer coefficient)
    - D₁, D₂, D₃ = ความหนาของชั้นโครงสร้าง (นิ้ว)
    - m₂, m₃ = ค่าสัมประสิทธิ์การระบายน้ำ (drainage coefficient)
    
    **ชั้นโครงสร้าง:**
    - ชั้นที่ 1: ผิวทางลาดยาง (Asphalt Concrete)
    - ชั้นที่ 2: ชั้นหินคลุก (Base Course)
    - ชั้นที่ 3: ชั้นดินถมเสริม (Subbase Course)
    """)

# สร้าง tabs
tab1, tab2, tab3 = st.tabs(["📊 คำนวณ SN", "📚 ค่ามาตรฐาน", "ℹ️ คู่มือการใช้งาน"])

with tab1:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("ข้อมูลชั้นผิวทาง (Layer 1: Asphalt Concrete)")
        
        # ตัวเลือกสำหรับ a1
        a1_option = st.radio(
            "เลือกวิธีกำหนดค่า a₁:",
            ["ใช้ค่ามาตรฐาน", "กำหนดเอง"],
            key="a1_option"
        )
        
        if a1_option == "ใช้ค่ามาตรฐาน":
            a1 = st.selectbox(
                "ประเภทผิวทางลาดยาง:",
                options=[0.44, 0.40, 0.35],
                format_func=lambda x: f"Hot Mix Asphalt (a₁ = {x})" if x == 0.44 else 
                                     f"Emulsified Asphalt (a₁ = {x})" if x == 0.40 else 
                                     f"Cutback Asphalt (a₁ = {x})"
            )
        else:
            a1 = st.number_input("ค่า a₁ (Layer Coefficient):", min_value=0.0, max_value=1.0, value=0.44, step=0.01)
        
        D1 = st.number_input("D₁ - ความหนาชั้นผิวทาง (นิ้ว):", min_value=0.0, value=4.0, step=0.5)
        
        st.markdown("---")
        st.subheader("ข้อมูลชั้นหินคลุก (Layer 2: Base Course)")
        
        a2_option = st.radio(
            "เลือกวิธีกำหนดค่า a₂:",
            ["ใช้ค่ามาตรฐาน", "กำหนดเอง"],
            key="a2_option"
        )
        
        if a2_option == "ใช้ค่ามาตรฐาน":
            a2 = st.selectbox(
                "ประเภทชั้นหินคลุก:",
                options=[0.14, 0.12, 0.10, 0.08],
                format_func=lambda x: f"Crushed Stone (a₂ = {x})" if x == 0.14 else 
                                     f"Dense Graded (a₂ = {x})" if x == 0.12 else 
                                     f"Soil Cement (a₂ = {x})" if x == 0.10 else 
                                     f"Cement Treated (a₂ = {x})"
            )
        else:
            a2 = st.number_input("ค่า a₂ (Layer Coefficient):", min_value=0.0, max_value=1.0, value=0.14, step=0.01)
        
        D2 = st.number_input("D₂ - ความหนาชั้นหินคลุก (นิ้ว):", min_value=0.0, value=6.0, step=0.5)
        
        m2_option = st.selectbox(
            "m₂ - การระบายน้ำของชั้นหินคลุก:",
            options=[1.20, 1.00, 0.80, 0.60],
            format_func=lambda x: f"ดีเยี่ยม (Excellent) - m₂ = {x}" if x == 1.20 else 
                                 f"ดี (Good) - m₂ = {x}" if x == 1.00 else 
                                 f"ปานกลาง (Fair) - m₂ = {x}" if x == 0.80 else 
                                 f"แย่ (Poor) - m₂ = {x}"
        )
    
    with col2:
        st.subheader("ข้อมูลชั้นดินถมเสริม (Layer 3: Subbase Course)")
        
        a3_option = st.radio(
            "เลือกวิธีกำหนดค่า a₃:",
            ["ใช้ค่ามาตรฐาน", "กำหนดเอง"],
            key="a3_option"
        )
        
        if a3_option == "ใช้ค่ามาตรฐาน":
            a3 = st.selectbox(
                "ประเภทชั้นดินถมเสริม:",
                options=[0.11, 0.10, 0.08, 0.06],
                format_func=lambda x: f"Crushed Stone (a₃ = {x})" if x == 0.11 else 
                                     f"Sand Gravel (a₃ = {x})" if x == 0.10 else 
                                     f"Stabilized Subgrade (a₃ = {x})" if x == 0.08 else 
                                     f"Natural Subgrade (a₃ = {x})"
            )
        else:
            a3 = st.number_input("ค่า a₃ (Layer Coefficient):", min_value=0.0, max_value=1.0, value=0.11, step=0.01)
        
        D3 = st.number_input("D₃ - ความหนาชั้นดินถมเสริม (นิ้ว):", min_value=0.0, value=8.0, step=0.5)
        
        m3_option = st.selectbox(
            "m₃ - การระบายน้ำของชั้นดินถมเสริม:",
            options=[1.20, 1.00, 0.80, 0.60],
            format_func=lambda x: f"ดีเยี่ยม (Excellent) - m₃ = {x}" if x == 1.20 else 
                                 f"ดี (Good) - m₃ = {x}" if x == 1.00 else 
                                 f"ปานกลาง (Fair) - m₃ = {x}" if x == 0.80 else 
                                 f"แย่ (Poor) - m₃ = {x}"
        )
        
        st.markdown("---")
        st.markdown("### ")
        
        # ปุ่มคำนวณ
        calculate_btn = st.button("🧮 คำนวณ Structure Number", type="primary", use_container_width=True)
    
    # คำนวณ SN
    if calculate_btn:
        SN1 = a1 * D1
        SN2 = a2 * D2 * m2_option
        SN3 = a3 * D3 * m3_option
        SN_total = SN1 + SN2 + SN3
        
        st.markdown("---")
        st.markdown("## 📈 ผลการคำนวณ")
        
        col_result1, col_result2, col_result3, col_result4 = st.columns(4)
        
        with col_result1:
            st.metric(label="SN₁ (ชั้นผิวทาง)", value=f"{SN1:.3f}")
        
        with col_result2:
            st.metric(label="SN₂ (ชั้นหินคลุก)", value=f"{SN2:.3f}")
        
        with col_result3:
            st.metric(label="SN₃ (ชั้นดินถมเสริม)", value=f"{SN3:.3f}")
        
        with col_result4:
            st.metric(label="🎯 SN รวม", value=f"{SN_total:.3f}")
        
        # แสดงรายละเอียดการคำนวณ
        st.markdown("### รายละเอียดการคำนวณ")
        
        st.write(f"""
        **สูตร:** SN = a₁D₁ + a₂D₂m₂ + a₃D₃m₃
        
        **การแทนค่า:**
        - SN₁ = {a1} × {D1} = **{SN1:.3f}**
        - SN₂ = {a2} × {D2} × {m2_option} = **{SN2:.3f}**
        - SN₃ = {a3} × {D3} × {m3_option} = **{SN3:.3f}**
        
        **SN รวม = {SN1:.3f} + {SN2:.3f} + {SN3:.3f} = {SN_total:.3f}**
        """)
        
        # การประเมินความเหมาะสม
        st.markdown("### 📊 การประเมินผล")
        if SN_total < 3.0:
            st.warning("⚠️ ค่า SN ต่ำ - เหมาะสำหรับถนนที่มีการจราจรน้อย")
        elif 3.0 <= SN_total < 5.0:
            st.info("ℹ️ ค่า SN ปานกลาง - เหมาะสำหรับถนนที่มีการจราจรปานกลาง")
        else:
            st.success("✅ ค่า SN สูง - เหมาะสำหรับถนนที่มีการจราจรหนาแน่น")

with tab2:
    st.subheader("📚 ค่าสัมประสิทธิ์มาตรฐาน (AASHTO 1993)")
    
    col_t1, col_t2 = st.columns(2)
    
    with col_t1:
        st.markdown("### Layer Coefficients (a)")
        st.markdown("""
        **ชั้นผิวทาง (Layer 1):**
        - Hot Mix Asphalt: 0.44
        - Emulsified Asphalt: 0.40
        - Cutback Asphalt: 0.35
        
        **ชั้นหินคลุก (Layer 2):**
        - Crushed Stone: 0.14
        - Dense Graded: 0.12
        - Soil Cement: 0.10
        - Cement Treated: 0.08
        
        **ชั้นดินถมเสริม (Layer 3):**
        - Crushed Stone: 0.11
        - Sand Gravel: 0.10
        - Stabilized Subgrade: 0.08
        - Natural Subgrade: 0.06
        """)
    
    with col_t2:
        st.markdown("### Drainage Coefficients (m)")
        st.markdown("""
        **คุณภาพการระบายน้ำ:**
        
        | คุณภาพ | ค่า m | คำอธิบาย |
        |--------|-------|----------|
        | Excellent | 1.20 | ระบายน้ำได้ดีมาก |
        | Good | 1.00 | ระบายน้ำได้ดี |
        | Fair | 0.80 | ระบายน้ำได้ปานกลาง |
        | Poor | 0.60 | ระบายน้ำได้แย่ |
        
        **หมายเหตุ:** ค่า m ขึ้นอบกับ:
        - ระดับความชื้นที่โครงสร้างถูกเปิดเผย
        - เวลาที่น้ำระบายออกจากโครงสร้าง
        """)

with tab3:
    st.subheader("ℹ️ คู่มือการใช้งาน")
    st.markdown("""
    ### วิธีการใช้งาน
    
    1. **กรอกข้อมูลชั้นผิวทาง (Layer 1)**
       - เลือกประเภทหรือกำหนดค่า a₁ เอง
       - ระบุความหนา D₁ เป็นนิ้ว
    
    2. **กรอกข้อมูลชั้นหินคลุก (Layer 2)**
       - เลือกประเภทหรือกำหนดค่า a₂ เอง
       - ระบุความหนา D₂ เป็นนิ้ว
       - เลือกคุณภาพการระบายน้ำ (m₂)
    
    3. **กรอกข้อมูลชั้นดินถมเสริม (Layer 3)**
       - เลือกประเภทหรือกำหนดค่า a₃ เอง
       - ระบุความหนา D₃ เป็นนิ้ว
       - เลือกคุณภาพการระบายน้ำ (m₃)
    
    4. **กดปุ่มคำนวณ** เพื่อดูผลลัพธ์
    
    ### หน่วยการวัด
    - ความหนาทั้งหมดใช้หน่วย **นิ้ว (inch)**
    - 1 นิ้ว = 2.54 เซนติเมตร
    - 1 นิ้ว = 25.4 มิลลิเมตร
    
    ### การตีความผลลัพธ์
    - **SN < 3.0**: เหมาะสำหรับถนนท้องถิ่นหรือการจราจรเบา
    - **SN 3.0-5.0**: เหมาะสำหรับถนนสายหลักหรือการจราจรปานกลาง
    - **SN > 5.0**: เหมาะสำหรับทางหลวงหรือการจราจรหนาแน่น
    
    ### อ้างอิง
    AASHTO Guide for Design of Pavement Structures, 1993
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "Structure Number Calculator | Based on AASHTO 1993 Standard"
    "</div>",
    unsafe_allow_html=True
)
