import { useState } from "react"
import Upload from "./components/Upload"
import Chat from "./components/Chat"
import Player from "./components/Player"

function App() {
  const [mediaUrl, setMediaUrl] = useState(null)
  const [timestamp, setTimestamp] = useState(0)

  return (
    <div style={styles.container}>
      <h1>AI Document & Multimedia Q&A</h1>

      <Upload setMediaUrl={setMediaUrl} />
      <Chat setTimestamp={setTimestamp} />
      <Player mediaUrl={mediaUrl} timestamp={timestamp} />
    </div>
  )
}

const styles = {
  container: {
    maxWidth: "800px",
    margin: "auto",
    fontFamily: "Arial"
  }
}

export default App
