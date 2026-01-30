import { useEffect, useRef } from "react"

function Player({ mediaUrl, timestamp }) {
  const mediaRef = useRef()

  useEffect(() => {
    if (mediaRef.current) {
      mediaRef.current.currentTime = timestamp
    }
  }, [timestamp])

  if (!mediaUrl) return null

  return (
    <div style={styles.box}>
      <h3>Media Player (Timestamp Jump Enabled)</h3>

      {mediaUrl.includes("video") ? (
        <video ref={mediaRef} src={mediaUrl} controls width="100%" />
      ) : (
        <audio ref={mediaRef} src={mediaUrl} controls />
      )}
    </div>
  )
}

const styles = {
  box: {
    padding: "10px",
    border: "1px solid gray"
  }
}

export default Player
