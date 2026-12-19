
import streamlit as st


QUESTIONS = {
    "Easy": [
        {
            "question": "Write a program to add two numbers.",
            "example": "Input: 5, 3\nOutput: 8",
            "starter": "a = int(input())\nb = int(input())\n# Write your code",
            "tests": [
                {"input": "5\n3\n", "expected": "8"},
                {"input": "10\n20\n", "expected": "30"}
            ],
            "hint": "Use the + operator.",
            "solution": "a = int(input())\nb = int(input())\nprint(a + b)"
        },
        {
            "question": "Write a program to check whether a number is even or odd.",
            "example": "Input: 4\nOutput: Even",
            "starter": "n = int(input())\n# Write your code",
            "tests": [
                {"input": "4\n", "expected": "Even"},
                {"input": "7\n", "expected": "Odd"}
            ],
            "hint": "Use the modulus operator (%).",
            "solution": "n = int(input())\nif n % 2 == 0:\n    print('Even')\nelse:\n    print('Odd')"
        },
        {
            "question": "Write a program to find the largest of two numbers.",
            "example": "Input: 10, 20\nOutput: 20",
            "starter": "a = int(input())\nb = int(input())\n# Write your code",
            "tests": [
                {"input": "10\n20\n", "expected": "20"},
                {"input": "50\n30\n", "expected": "50"}
            ],
            "hint": "Compare the two numbers using if-else.",
            "solution": "a = int(input())\nb = int(input())\nprint(max(a, b))"
        }
    ],
    "Medium": [
        {
            "question": "Write a program to check whether a number is prime.",
            "example": "Input: 7\nOutput: Prime",
            "starter": "n = int(input())\n# Write your code",
            "tests": [
                {"input": "7\n", "expected": "Prime"},
                {"input": "8\n", "expected": "Not Prime"}
            ],
            "hint": "A prime number has exactly two factors.",
            "solution": "n = int(input())\nif n < 2:\n    print('Not Prime')\nelse:\n    for i in range(2, n):\n        if n % i == 0:\n            print('Not Prime')\n            break\n    else:\n        print('Prime')"
        },
        {
            "question": "Write a program to reverse a string.",
            "example": "Input: hello\nOutput: olleh",
            "starter": "s = input()\n# Write your code",
            "tests": [
                {"input": "hello\n", "expected": "olleh"},
                {"input": "python\n", "expected": "nohtyp"}
            ],
            "hint": "Try string slicing with a step of -1.",
            "solution": "s = input()\nprint(s[::-1])"
        }
    ],
    "Hard": [
        {
            "question": "Write a program to find the factorial of a number.",
            "example": "Input: 5\nOutput: 120",
            "starter": "n = int(input())\n# Write your code",
            "tests": [
                {"input": "5\n", "expected": "120"},
                {"input": "4\n", "expected": "24"}
            ],
            "hint": "Multiply all integers from 1 to n.",
            "solution": "n = int(input())\nfact = 1\nfor i in range(1, n + 1):\n    fact *= i\nprint(fact)"
        },
        {
            "question": "Write a program to print the Fibonacci series up to n terms.",
            "example": "Input: 5\nOutput: 0 1 1 2 3",
            "starter": "n = int(input())\n# Write your code",
            "tests": [
                {"input": "5\n", "expected": "0 1 1 2 3"},
                {"input": "6\n", "expected": "0 1 1 2 3 5"}
            ],
            "hint": "Each next number is the sum of the previous two.",
            "solution": "n = int(input())\na, b = 0, 1\nresult = []\nfor i in range(n):\n    result.append(str(a))\n    a, b = b, a + b\nprint(' '.join(result))"
        }
    ]
}


def check_code(code, test_input, expected):
    # Runs student code with a restricted namespace.
    # This is suitable only for a local learning demo, not a public server.
    import io
    import contextlib

    safe_builtins = {
        "print": print,
        "input": input,
        "int": int,
        "str": str,
        "float": float,
        "range": range,
        "len": len,
        "max": max,
        "min": min,
        "sum": sum,
        "abs": abs,
        "enumerate": enumerate
    }

    inputs = iter(test_input.splitlines())
    output = io.StringIO()

    def mock_input():
        return next(inputs)

    try:
        compiled = compile(code, "<student_code>", "exec")
        with contextlib.redirect_stdout(output):
            exec(compiled, {"__builtins__": safe_builtins, "input": mock_input})

        actual = output.getvalue().strip()
        return actual == expected.strip(), actual, None

    except Exception as e:
        return False, "", str(e)


def show_coding_practice():

    st.title("💻 Coding Practice")
    st.write("Improve your programming skills by solving coding challenges.")

    difficulty = st.selectbox(
        "Select Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    questions = QUESTIONS[difficulty]

    if "coding_question_index" not in st.session_state:
        st.session_state.coding_question_index = 0

    if "coding_difficulty" not in st.session_state:
        st.session_state.coding_difficulty = difficulty

    if st.session_state.coding_difficulty != difficulty:
        st.session_state.coding_question_index = 0
        st.session_state.coding_difficulty = difficulty

    index = st.session_state.coding_question_index

    if index >= len(questions):
        index = 0
        st.session_state.coding_question_index = 0

    question = questions[index]

    st.progress((index + 1) / len(questions))
    st.caption(f"Question {index + 1} of {len(questions)}")

    st.subheader(f"🧩 {question['question']}")

    st.markdown("**Example:**")
    st.code(question["example"])

    st.markdown("**Write your Python code:**")

    code = st.text_area(
        "Code Editor",
        value=question["starter"],
        height=250,
        key=f"code_{difficulty}_{index}"
    )

    if st.button("▶ Run & Check Code"):
        if not code.strip():
            st.warning("Please write some code first.")
        else:
            passed = 0

            for test in question["tests"]:
                success, actual, error = check_code(
                    code,
                    test["input"],
                    test["expected"]
                )

                if success:
                    passed += 1

                if error:
                    st.error(f"Execution error: {error}")
                    break

            if passed == len(question["tests"]):
                st.success("🎉 Excellent! All test cases passed!")
                st.balloons()
            else:
                st.error(
                    f"{passed} out of {len(question['tests'])} "
                    "test cases passed."
                )

    if st.button("💡 Show Hint"):
        st.info(question["hint"])

    if st.button("📖 Show Solution"):
        st.code(question["solution"], language="python")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Previous Question"):
            st.session_state.coding_question_index = max(0, index - 1)
            st.rerun()

    with col2:
        if st.button("Next Question ➡"):
            st.session_state.coding_question_index = (
                index + 1
            ) % len(questions)
            st.rerun()
