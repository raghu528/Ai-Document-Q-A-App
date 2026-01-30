import axios from "axios"

function Upload({ setMediaUrl }) {
  const handleUpload = async (e) => {
    const file = e.target.files[0]
    const formData = new FormData()
    formData.append("file", file)

    await axios.post("http://127.0.0.1:8000/upload/", formData)

    const localUrl = URL.createObjectURL(file)
    setMediaUrl(localUrl)

    alert("File uploaded successfully!")
  }

  return (
    <div style={styles.box}>
      <h3>Upload PDF / Audio / Video</h3>
      <input type="file" onChange={handleUpload} />
    </div>
  )
}

const styles = {
  box: {
    padding: "10px",
    border: "1px solid gray",
    marginBottom: "10px"
  }
}

export default Upload
