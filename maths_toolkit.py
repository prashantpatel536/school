import streamlit as st
import sympy as sp
from googletrans import Translator
from gtts import gTTS

# Page Title
st.title("📘 AI Powered Maths Toolkit (Gujarati + English)")
st.write("Solve equations, simplify expressions, and calculate geometry with step-by-step explanations!")

# Translator
translator = Translator()

# Tabs for different tools
tab1, tab2 = st.tabs(["🧮 Equation/Expression Solver", "📐 Geometry Calculator"])

# ----------------------------
# 🔹 TAB 1: Equation / Expression Solver
# ----------------------------
with tab1:
    problem = st.text_input("Enter a math problem (e.g., 2x+5=15, simplify 24*15, x^2-5x+6=0):")

    if st.button("Solve Problem"):
        try:
            x, y, z = sp.symbols('x y z')

            if "=" in problem:
                left, right = problem.split("=")
                eq = sp.Eq(sp.sympify(left), sp.sympify(right))
                solution = sp.solve(eq)
                explanation = f"Equation: {eq}\nSolution: {solution}"
            else:
                expr = sp.sympify(problem)
                simplified = sp.simplify(expr)
                explanation = f"Expression: {expr}\nSimplified: {simplified}"

            # Show English explanation
            st.success(explanation)

            # Translate to Gujarati
            guj_text = translator.translate(explanation, src="en", dest="gu").text
            st.info("Gujarati Explanation:")
            st.write(guj_text)

            # Generate audio files
            tts_en = gTTS(explanation, lang="en")
            tts_en.save("explanation_en.mp3")

            tts_gu = gTTS(guj_text, lang="gu")
            tts_gu.save("explanation_gu.mp3")

            # Play audio
            st.audio("explanation_en.mp3", format="audio/mp3")
            st.audio("explanation_gu.mp3", format="audio/mp3")

        except Exception as e:
            st.error(f"⚠️ Could not solve. Error: {e}")


# ----------------------------
# 🔹 TAB 2: Geometry Calculator
# ----------------------------
with tab2:
    st.subheader("Geometry Calculator")

    shape = st.selectbox("Choose a shape:", 
                         ["Circle", "Rectangle", "Square", "Triangle", "Cylinder", "Cube", "Sphere"])

    if shape == "Circle":
        r = st.number_input("Enter radius (cm):", min_value=0.0)
        if st.button("Calculate Circle"):
            area = sp.pi * r**2
            circ = 2 * sp.pi * r
            result = f"Area = {area:.2f} cm²\nCircumference = {circ:.2f} cm"
            st.success(result)

    elif shape == "Rectangle":
        l = st.number_input("Enter length (cm):", min_value=0.0)
        b = st.number_input("Enter breadth (cm):", min_value=0.0)
        if st.button("Calculate Rectangle"):
            area = l * b
            peri = 2 * (l + b)
            result = f"Area = {area:.2f} cm²\nPerimeter = {peri:.2f} cm"
            st.success(result)

    elif shape == "Square":
        a = st.number_input("Enter side length (cm):", min_value=0.0)
        if st.button("Calculate Square"):
            area = a**2
            peri = 4 * a
            result = f"Area = {area:.2f} cm²\nPerimeter = {peri:.2f} cm"
            st.success(result)

    elif shape == "Triangle":
        b = st.number_input("Enter base (cm):", min_value=0.0)
        h = st.number_input("Enter height (cm):", min_value=0.0)
        if st.button("Calculate Triangle"):
            area = 0.5 * b * h
            result = f"Area = {area:.2f} cm²"
            st.success(result)

    elif shape == "Cylinder":
        r = st.number_input("Enter radius (cm):", min_value=0.0)
        h = st.number_input("Enter height (cm):", min_value=0.0)
        if st.button("Calculate Cylinder"):
            vol = sp.pi * r**2 * h
            tsa = 2 * sp.pi * r * (r + h)
            result = f"Volume = {vol:.2f} cm³\nSurface Area = {tsa:.2f} cm²"
            st.success(result)

    elif shape == "Cube":
        a = st.number_input("Enter side length (cm):", min_value=0.0)
        if st.button("Calculate Cube"):
            vol = a**3
            sa = 6 * a**2
            result = f"Volume = {vol:.2f} cm³\nSurface Area = {sa:.2f} cm²"
            st.success(result)

    elif shape == "Sphere":
        r = st.number_input("Enter radius (cm):", min_value=0.0)
        if st.button("Calculate Sphere"):
            vol = (4/3) * sp.pi * r**3
            sa = 4 * sp.pi * r**2
            result = f"Volume = {vol:.2f} cm³\nSurface Area = {sa:.2f} cm²"
            st.success(result)
