import streamlit as st

# 🌡️ Temperature Converter Function
def convert_temperature(temperature, unit):
    if unit == 'F':
        # Convert Fahrenheit to Celsius
        result = (temperature - 32) * 5 / 9
        return round(result, 2)
    elif unit == 'C':
        # Convert Celsius to Fahrenheit
        result = (temperature * 9 / 5) + 32
        return round(result, 2)
    else:
        return "Invalid unit! Please use 'C' or 'F'."


# 🎨 Streamlit App Layout
st.set_page_config(page_title="Temperature Converter", page_icon="🌡️", layout="centered")

st.title("🌡️ Temperature Converter")
st.write("Convert between Celsius and Fahrenheit instantly!")

# Input Section
temperature = st.number_input("Enter Temperature Value:", value=0.0, step=0.1)
unit = st.radio("Select the Input Unit:", ('C', 'F'))

# Convert Button
if st.button("Convert Temperature"):
    converted = convert_temperature(temperature, unit)
    if unit == 'C':
        st.success(f"{temperature}°C = {converted}°F")
    elif unit == 'F':
        st.success(f"{temperature}°F = {converted}°C")

# Footer
st.markdown("---")
st.caption("Developed by **Sreehari C Nair** | Internship Assignment Project")
