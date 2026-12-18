import streamlit as st
import requests
import streamlit.components.v1 as components

API_URL1 = "http://localhost:8000/upload"
API_URL2 = "http://localhost:8000/process"

st.set_page_config(page_title="RAG Document Processor", layout="wide")

st.title("RAG Document Processor")
left, right = st.columns([1, 1])

# photo = st.file_uploader(
# "Upload your document",
# type=["pdf"]
# )
# LEFT SIDE
with left:
    uploaded_files = st.file_uploader(
        "Upload your folder (select multiple PDFs)",
        type=["pdf"],
        accept_multiple_files=True,
    )
    st.markdown("Enter your question below")

    if uploaded_files is not None:

        st.write(f"Total PDFs uploaded: {len(uploaded_files)}")

        for file in uploaded_files:
            st.write(file.name)

        if st.button("Extract"):

            file_input = [
                ("files", (file.name, file.getvalue(), "application/pdf"))
                for file in uploaded_files
            ]

            response = requests.post(API_URL1, files=file_input, timeout=600)

            if response.status_code == 200:

                data = response.json()

                st.success("folder processed successfully!")

                # st.text_area(
                #     "text Extracted successfully",

                #     height=400
                # )

            else:
                st.error(response.text)

    prompt = st.text_input("Prompt")

    question = st.text_input("Question", key="question_input")

    if st.button("send question"):

        if question.strip().lower() == "exit":

            st.success("Returning to home page...")

            st.link_button("Return to Home Page", "http://localhost:8000/")

            st.stop()

        elif question.strip() == "":
            st.warning("Please enter a question.")

        else:

            input_data2 = {"prompt": prompt, "question": question}

            try:
                response = requests.post(API_URL2, json=input_data2, timeout=600)

                if response.status_code == 200:

                    result = response.json()
                    st.session_state.response_data = result["response_data"]
                    st.session_state.database = result["database"]

                    # inference = result["inference_response"]["response"]
                    response_data = result["response_data"]

                    st.success("Response received successfully!")
                    # st.text_area(
                    #     "question",
                    #     question,
                    # )
                    st.text_area("response_data", response_data, height=400)
                    # st.text_area(
                    #     "database",
                    #     result["database"],
                    #     height=400
                    # )

                    # st.write("🤖 LLM Response:")
                    # st.write(inference)

                else:
                    st.error(f"API Error: {response.status_code}")
                    st.write(response.text)

            except requests.exceptions.ConnectionError:
                st.error(
                    "❌ Could not connect to the FastAPI server. Make sure it's running."
                )

            except requests.exceptions.Timeout:
                st.error("❌ Request timed out.")

            except Exception as e:
                st.error(f"Error: {e}")

with right:
    # st.header("Generated Response")

    # st.text_area("Response", st.session_state.get("response_data", ""), height=400)

    st.header("history of questions and answers")

    # st.text_area("Database", st.session_state.get("database", ""), height=400)
    database = st.session_state.get("database", {})

    formatted_database = ""

    for key, value in database.items():

        formatted_database += f"{key}\n"
        formatted_database += f"\n{value}\n\n"
        formatted_database += "-" * 50 + "\n\n"

    st.text_area(
        "Database",
        formatted_database,
        height=400
    )
