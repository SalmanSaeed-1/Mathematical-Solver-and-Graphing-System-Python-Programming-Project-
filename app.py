# These libraries are used to build the app, solve maths problems, handle matrices, and draw graphs.
import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt


# I am using x as the main variable for all mathematical expressions in this project.
x = sp.Symbol("x")




def convert_expression(user_input):
    """
    Converts user input into a SymPy expression.
    Allows the user to write ^ instead of **.
    Example: x^2 becomes x**2
    """

    # Many students write powers using ^, so this line changes it into Python format.
    user_input = user_input.replace("^", "**")

    # Only these mathematical functions are allowed so the input can be safely understood by SymPy.
    allowed_functions = {
        "x": x,
        "sin": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
        "sec": sp.sec,
        "csc": sp.csc,
        "cot": sp.cot,
        "log": sp.log,
        "ln": sp.log,
        "exp": sp.exp,
        "sqrt": sp.sqrt,
        "pi": sp.pi,
        "E": sp.E,
        "abs": sp.Abs,
    }

    # This converts the typed text into a real symbolic expression that Python can solve.
    return sp.sympify(user_input, locals=allowed_functions)


def text_to_matrix(text):
    """
    Converts matrix input like:
    1 2 3
    4 5 6

    into a NumPy matrix.
    """

    # The user enters each matrix row on a new line, so I split the text line by line.
    rows = text.strip().split("\n")
    matrix = []

    for row in rows:
        if row.strip() != "":
            # Each number in a row is separated by spaces and converted into float values.
            values = [float(value) for value in row.split()]
            matrix.append(values)

    # This check avoids errors if the user forgets to enter any matrix values.
    if len(matrix) == 0:
        raise ValueError("Matrix cannot be empty.")

    row_length = len(matrix[0])

    # All rows should have equal length; otherwise, it is not a valid matrix.
    for row in matrix:
        if len(row) != row_length:
            raise ValueError("All rows must have the same number of columns.")

    # Finally, the matrix is returned as a NumPy array so matrix operations can be performed.
    return np.array(matrix, dtype=float)


# PAGE CONFIGURATION
# This part controls the basic look and layout of the Streamlit web page.

st.set_page_config(
    page_title="Mathematical Solver",
    page_icon="📘",
    layout="wide"
)

st.title("📘 Mathematical Solver and Graphing System")
st.write(
    "A Python-based web application for differentiation, integration, equation solving, "
    "limits, graph plotting, function evaluation, polynomial analysis, and matrix operations."
)

# Tabs are used to divide the project into separate mathematical tools.
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(
    [
        "Derivative",
        "Integration",
        "Equation Solver",
        "Limit & Graph",
        "Function Value",
        "Polynomial Info",
        "Matrix Solver"
    ]
)


# TAB 1: DERIVATIVE SOLVER
# This section calculates the derivative of the function entered by the user.

with tab1:
    st.header("Derivative Solver")

    derivative_input = st.text_input(
        "Enter function f(x)",
        value="x^2 + 3*x + 2",
        key="derivative_input"
    )

    # This option allows the user to find the derivative value at one specific x value.
    evaluate_derivative = st.checkbox(
        "Evaluate derivative at a specific point",
        key="evaluate_derivative_checkbox"
    )

    if evaluate_derivative:
        derivative_point = st.number_input(
            "Enter value of x",
            value=2.0,
            key="derivative_point"
        )

    if st.button("Find Derivative", key="derivative_button"):
        try:
            # First the input is converted, then SymPy differentiates it with respect to x.
            expression = convert_expression(derivative_input)
            derivative = sp.diff(expression, x)

            st.subheader("Result")

            st.write("Original Function:")
            st.latex(f"f(x) = {sp.latex(expression)}")

            st.write("Derivative:")
            st.latex(f"f^{{\\prime}}(x) = {sp.latex(derivative)}")

            if evaluate_derivative:
                derivative_value = derivative.subs(x, derivative_point)

                st.write("Derivative Value at Given Point:")
                st.latex(
                    f"f^{{\\prime}}({derivative_point}) = {sp.latex(derivative_value)}"
                )
                st.write("Decimal value:", float(derivative_value.evalf()))

        except Exception as e:
            st.error(f"Invalid input: {e}") 


# TAB 2: INTEGRATION SOLVER
# This section handles both indefinite and definite integration.

with tab2:
    st.header("Integration Solver")

    integration_input = st.text_input(
        "Enter function f(x)",
        value="x^2 + 3*x",
        key="integration_input"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Indefinite Integration")

        if st.button("Find Indefinite Integral", key="indefinite_integral_button"):
            try:
                # The function is converted and then integrated symbolically.
                expression = convert_expression(integration_input)
                integral = sp.integrate(expression, x)

                st.write("Original Function:")
                st.latex(f"f(x) = {sp.latex(expression)}")

                st.write("Indefinite Integral:")
                st.latex(f"\\int f(x)\\,dx = {sp.latex(integral)} + C")

            except Exception as e:
                st.error(f"Invalid input: {e}")

    with col2:
        st.subheader("Definite Integration")

        lower_limit = st.number_input(
            "Lower limit",
            value=0.0,
            key="lower_limit"
        )

        upper_limit = st.number_input(
            "Upper limit",
            value=5.0,
            key="upper_limit"
        )

        if st.button("Find Definite Integral", key="definite_integral_button"):
            try:
                expression = convert_expression(integration_input)

                # For definite integration, lower and upper limits are also passed to SymPy.
                definite_integral = sp.integrate(
                    expression,
                    (x, lower_limit, upper_limit)
                )

                st.write("Original Function:")
                st.latex(f"f(x) = {sp.latex(expression)}")

                st.write("Definite Integral:")
                st.latex(
                    f"\\int_{{{lower_limit}}}^{{{upper_limit}}} f(x)\\,dx "
                    f"= {sp.latex(definite_integral)}"
                )

                st.write("Decimal value:", float(definite_integral.evalf()))

            except Exception as e:
                st.error(f"Invalid input: {e}")


# TAB 3: EQUATION SOLVER
# This section solves equations and finds the possible values of x.

with tab3:
    st.header("Equation Solver")

    equation_input = st.text_input(
        "Enter equation",
        value="x^2 - 5*x + 6 = 0",
        key="equation_input"
    )

    st.info("You can enter equations such as: x^2 - 5*x + 6 = 0")

    if st.button("Solve Equation", key="equation_button"):
        try:
            user_input = equation_input.replace("^", "**")

            # If the user writes a complete equation, both sides are separated and solved.
            if "=" in user_input:
                left_side, right_side = user_input.split("=")
                left_expression = convert_expression(left_side)
                right_expression = convert_expression(right_side)
                equation = sp.Eq(left_expression, right_expression)
                solutions = sp.solve(equation, x)
            else:
                # If there is no equal sign, the expression is treated as equal to zero.
                expression = convert_expression(user_input)
                solutions = sp.solve(expression, x)

            st.subheader("Solutions")

            if len(solutions) == 0:
                st.warning("No solution found.")
            else:
                for solution in solutions:
                    st.latex(f"x = {sp.latex(solution)}")

        except Exception as e:
            st.error(f"Invalid equation: {e}")



# TAB 4: LIMIT SOLVER AND GRAPH PLOTTER
# This section calculates limits and also draws the graph of the selected function.

with tab4:
    st.header("Limit Solver and Graph Plotter")

    limit_graph_input = st.text_input(
        "Enter function f(x)",
        value="sin(x)/x",
        key="limit_graph_input"
    )

    st.subheader("Limit Solver")

    point_input = st.text_input(
        "Enter point where x approaches",
        value="0",
        key="limit_point_input"
    )

    st.info("For infinity, write: infinity. For negative infinity, write: -infinity.")

    if st.button("Find Limit", key="limit_button"):
        try:
            expression = convert_expression(limit_graph_input)

            # Special text is used for infinity because it cannot be entered as a normal number.
            if point_input.lower() == "infinity":
                point = sp.oo
            elif point_input.lower() == "-infinity":
                point = -sp.oo
            else:
                point = float(point_input)

            limit_value = sp.limit(expression, x, point)

            st.write("Limit Result:")
            st.latex(
                f"\\lim_{{x \\to {point_input}}} {sp.latex(expression)} "
                f"= {sp.latex(limit_value)}"
            )

        except Exception as e:
            st.error(f"Limit could not be calculated: {e}")

    st.subheader("Graph Plotter")

    col1, col2 = st.columns(2)

    with col1:
        start_value = st.number_input(
            "Graph start value",
            value=-10.0,
            key="graph_start"
        )

    with col2:
        end_value = st.number_input(
            "Graph end value",
            value=10.0,
            key="graph_end"
        )

    if st.button("Plot Graph", key="graph_button"):
        try:
            expression = convert_expression(limit_graph_input)

            if start_value >= end_value:
                st.error("Start value must be less than end value.")
            else:
                # 500 points are generated between the start and end values to make the graph smooth.
                x_values = np.linspace(start_value, end_value, 500)

                # lambdify changes the symbolic expression into a numerical function for plotting.
                function = sp.lambdify(x, expression, "numpy")
                y_values = function(x_values)

                if np.isscalar(y_values):
                    y_values = np.full_like(x_values, y_values, dtype=float)

                y_values = np.array(y_values, dtype=np.complex128)

                # Complex or infinite values are removed so that only valid graph points are plotted.
                real_mask = np.isreal(y_values)
                x_values = x_values[real_mask]
                y_values = np.real(y_values[real_mask])

                finite_mask = np.isfinite(y_values)
                x_values = x_values[finite_mask]
                y_values = y_values[finite_mask]

                if len(x_values) == 0:
                    st.error("Graph cannot be plotted because no real finite values were found.")
                else:
                    # Matplotlib is used here to create and display the graph inside Streamlit.
                    fig, ax = plt.subplots(figsize=(8, 5))
                    ax.plot(x_values, y_values, label=f"f(x) = {expression}")
                    ax.axhline(0, linewidth=0.8)
                    ax.axvline(0, linewidth=0.8)
                    ax.set_xlabel("x")
                    ax.set_ylabel("f(x)")
                    ax.set_title("Graph of Function")
                    ax.legend()
                    ax.grid(True)

                    st.pyplot(fig)

        except Exception as e:
            st.error(f"Graph could not be plotted: {e}")


# TAB 5: FUNCTION VALUE CALCULATOR
# This section substitutes a given x value into the function.

with tab5:
    st.header("Function Value Calculator")

    function_value_input = st.text_input(
        "Enter function f(x)",
        value="x^2 + 3*x + 2",
        key="function_value_input"
    )

    x_value = st.number_input(
        "Enter value of x",
        value=2.0,
        key="function_x_value"
    )

    if st.button("Calculate Function Value", key="function_value_button"):
        try:
            # The selected x value is substituted into the expression to calculate f(x).
            expression = convert_expression(function_value_input)
            result = expression.subs(x, x_value)

            st.subheader("Result")

            st.write("Original Function:")
            st.latex(f"f(x) = {sp.latex(expression)}")

            st.write("Function Value:")
            st.latex(f"f({x_value}) = {sp.latex(result)}")

            st.write("Decimal value:", float(result.evalf()))

        except Exception as e:
            st.error(f"Function value could not be calculated: {e}")


# TAB 6: POLYNOMIAL INFORMATION
# This section gives basic information about a polynomial such as degree, coefficients, and roots.

with tab6:
    st.header("Polynomial Information")

    polynomial_input = st.text_input(
        "Enter polynomial function",
        value="x^2 - 5*x + 6",
        key="polynomial_input"
    )

    st.info("This section works best for polynomial functions such as x^2 - 5*x + 6.")

    if st.button("Analyze Polynomial", key="polynomial_button"):
        try:
            expression = convert_expression(polynomial_input)
            # SymPy Poly is used because it makes polynomial properties easier to find.
            polynomial = sp.Poly(expression, x)

            degree = polynomial.degree()
            coefficients = polynomial.all_coeffs()
            roots = sp.solve(expression, x)

            st.subheader("Polynomial Analysis")

            st.write("Polynomial:")
            st.latex(f"p(x) = {sp.latex(expression)}")

            st.write("Degree:")
            st.write(degree)

            st.write("Coefficients:")
            st.write(coefficients)

            st.write("Roots:")

            if len(roots) == 0:
                st.warning("No roots found.")
            else:
                for root in roots:
                    st.latex(f"x = {sp.latex(root)}")

        except Exception as e:
            st.error(f"Polynomial analysis failed: {e}")


# TAB 7: MATRIX SOLVER
# This section performs common matrix operations using NumPy.

with tab7:
    st.header("General Matrix Solver")

    st.write("Enter matrix values row by row. Separate numbers with spaces.")

    st.write("Example for a 2x3 matrix:")
    st.code("1 2 3\n4 5 6")

    matrix_a_text = st.text_area(
        "Matrix A",
        value="1 2\n3 4",
        key="matrix_a_text"
    )

    operation = st.selectbox(
        "Select Matrix Operation",
        [
            "Matrix Information",
            "Transpose",
            "Determinant",
            "Inverse",
            "Scalar Multiplication",
            "Addition A + B",
            "Subtraction A - B",
            "Multiplication A × B",
            "Solve AX = B"
        ],
        key="matrix_operation"
    )

    matrix_b_text = None

    if operation in ["Addition A + B", "Subtraction A - B", "Multiplication A × B"]:
        matrix_b_text = st.text_area(
            "Matrix B",
            value="5 6\n7 8",
            key="matrix_b_text"
        )

    if operation == "Scalar Multiplication":
        scalar = st.number_input(
            "Enter scalar value",
            value=2.0,
            key="scalar_value"
        )

    if operation == "Solve AX = B":
        constants_text = st.text_input(
            "Enter constants B separated by spaces",
            value="5 11",
            key="constants_text"
        )

    if st.button("Perform Matrix Operation", key="matrix_button"):
        try:
            # Matrix A is converted from text input into a NumPy matrix before doing any operation.
            A = text_to_matrix(matrix_a_text)

            st.subheader("Matrix A")
            st.write(A)

            # Rows and columns are checked because some operations only work for specific matrix shapes.
            rows, columns = A.shape

            if operation == "Matrix Information":
                st.write("Shape:", f"{rows} x {columns}")
                st.write("Rank:", np.linalg.matrix_rank(A))

                # Determinant and inverse are only possible for square matrices.
                if rows == columns:
                    determinant = np.linalg.det(A)

                    st.write("Matrix type: Square matrix")
                    st.write("Determinant:", round(determinant, 4))

                    if np.isclose(determinant, 0):
                        st.warning("Inverse is not available because determinant is zero.")
                    else:
                        st.success("Inverse is available.")
                else:
                    st.write("Matrix type: Rectangular matrix")
                    st.warning("Determinant and inverse are not available for non-square matrices.")

            elif operation == "Transpose":
                st.subheader("Transpose of Matrix A")
                st.write(A.T)

            elif operation == "Determinant":
                if rows == columns:
                    determinant = np.linalg.det(A)

                    st.subheader("Determinant")
                    st.write(round(determinant, 4))
                else:
                    st.error("Determinant is not available. Reason: Matrix must be square.")
                    st.write("Shape of Matrix A:", A.shape)

            elif operation == "Inverse":
                if rows != columns:
                    st.error("Inverse is not available. Reason: Matrix must be square.")
                    st.write("Shape of Matrix A:", A.shape)
                else:
                    determinant = np.linalg.det(A)

                    if np.isclose(determinant, 0):
                        st.error("Inverse is not available. Reason: Determinant is zero.")
                    else:
                        inverse = np.linalg.inv(A)

                        st.subheader("Inverse of Matrix A")
                        st.write(inverse)

            elif operation == "Scalar Multiplication":
                st.subheader("Scalar Multiplication Result")
                st.write(scalar * A)

            elif operation == "Addition A + B":
                B = text_to_matrix(matrix_b_text)

                st.subheader("Matrix B")
                st.write(B)

                # Addition is only possible when both matrices have the same shape.
                if A.shape == B.shape:
                    st.subheader("A + B")
                    st.write(A + B)
                else:
                    st.error("Addition is not available. Reason: Both matrices must have the same shape.")
                    st.write("Shape of A:", A.shape)
                    st.write("Shape of B:", B.shape)

            elif operation == "Subtraction A - B":
                B = text_to_matrix(matrix_b_text)

                st.subheader("Matrix B")
                st.write(B)

                # Subtraction also needs both matrices to have the same shape.
                if A.shape == B.shape:
                    st.subheader("A - B")
                    st.write(A - B)
                else:
                    st.error("Subtraction is not available. Reason: Both matrices must have the same shape.")
                    st.write("Shape of A:", A.shape)
                    st.write("Shape of B:", B.shape)

            elif operation == "Multiplication A × B":
                B = text_to_matrix(matrix_b_text)

                st.subheader("Matrix B")
                st.write(B)

                # Matrix multiplication works only when columns of A equal rows of B.
                if A.shape[1] == B.shape[0]:
                    product = np.dot(A, B)

                    st.subheader("A × B")
                    st.write(product)
                    st.write("Result shape:", product.shape)
                else:
                    st.error("Multiplication is not available.")
                    st.write("Reason: Columns of A must be equal to rows of B.")
                    st.write("Shape of A:", A.shape)
                    st.write("Shape of B:", B.shape)

            elif operation == "Solve AX = B":
                if rows != columns:
                    st.error("AX = B cannot be solved uniquely. Reason: Matrix A must be square.")
                    st.write("Shape of Matrix A:", A.shape)
                else:
                    determinant = np.linalg.det(A)

                    if np.isclose(determinant, 0):
                        st.error("AX = B cannot be solved uniquely. Reason: Determinant is zero.")
                    else:
                        # Constants are converted into a NumPy array before solving AX = B.
                        B = np.array([float(value) for value in constants_text.split()])

                        if len(B) != rows:
                            st.error(f"Number of constants must be {rows}.")
                        else:
                            # NumPy solves the system and returns the values of the unknowns.
                            solution = np.linalg.solve(A, B)

                            st.subheader("Solution")
                            for i, value in enumerate(solution):
                                st.write(f"x{i + 1} = {round(value, 4)}")

        except Exception as e:
            st.error(f"Matrix operation failed: {e}")