import { useState } from "react"
import axios from "axios"

function Chat({ setTimestamp }) {
  const [question, setQuestion] = useState("")
  const [answer, setAnswer] = useState("")

  const askBot = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/chat/",
        null,
        {
          params: {
            question: question
          }
        }
      )

      setAnswer(response.data.answer)
      setTimestamp(5)
    } catch (err) {
      setAnswer("Frontend error: Could not reach backend")
    }
  }

  return (
    <div style={styles.box}>
      <h3>Ask AI</h3>
      <input
        style={styles.input}
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask about your document or media..."
      />
      <button onClick={askBot}>Ask</button>

      <p><b>Answer:</b> {answer}</p>
    </div>
  )
}

const styles = {
  box: {
    padding: "10px",
    border: "1px solid gray",
    marginBottom: "10px"
  },
  input: {
    width: "70%",
    marginRight: "5px"
  }
}

export default Chat
