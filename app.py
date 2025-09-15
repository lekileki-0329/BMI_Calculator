import streamlit as st  

st.title("BMI Calculator")


weight = st.number_input("Enter your weight in Kilograms(KG):" , min_value =0.0,step=0.1)
height = st.number_input("Enter your height in metres(m):", min_value=0.0,step=0.01)


if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.success(f"Your BMI is: {bmi:.2f}")

        if bmi<18.5:
            st.info("you are underweight.")
        elif 18.5 <=bmi <24.9:
            st.success("you have a normal weight.") 
        elif 25 <=bmi < 29.9:
            st.success("you are overweight") 
        else:
            st.error("you are obese")
    else:
        st.error("please enter a valid height greater than zero.")            