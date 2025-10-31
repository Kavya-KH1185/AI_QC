document.addEventListener("DOMContentLoaded", () => {
    console.log("JS loaded successfully");

    const fileInput = document.getElementById("fileInput");
    const uploadBtn = document.getElementById("uploadBtn");

    const resultBox = document.getElementById("resultBox");
    const resFile = document.getElementById("resFile");
    const resType = document.getElementById("resType");
    const resDuration = document.getElementById("resDuration");
    const resSilenceCount = document.getElementById("resSilenceCount");
    const resSilence = document.getElementById("resSilence");
    const resTotalSilence = document.getElementById("resTotalSilence");
    const statusDiv = document.getElementById("status");

    // Create download button
    const downloadBtn = document.createElement("a");
    downloadBtn.id = "downloadBtn";
    downloadBtn.style.display = "none";
    downloadBtn.className = "download-btn";
    downloadBtn.textContent = "⬇️ Download Cleaned File";
    downloadBtn.setAttribute("download", ""); // force download
    resultBox.appendChild(downloadBtn);

    uploadBtn.addEventListener("click", async () => {
        const file = fileInput.files[0];
        if (!file) {
            statusDiv.innerHTML = "❌ No file selected";
            return;
        }

        statusDiv.innerHTML = "⏳ Uploading...";

        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch("http://127.0.0.1:5000/upload", {
                method: "POST",
                body: formData
            });

            if (!response.ok) throw new Error(`Server returned ${response.status}`);

            const data = await response.json();
            console.log("Data received:", data);

            // Format duration
            const durationSec = data.duration;
            const min = Math.floor(durationSec / 60);
            const sec = Math.floor(durationSec % 60);

            resFile.textContent = data.filename;
            resType.textContent = data.file_type;
            resDuration.textContent = `${min}m ${sec}s`;
            resSilenceCount.textContent = data.silences.length;

            resSilence.innerHTML = "";
            if (data.silences.length > 0) {
                data.silences.forEach((s, i) => {
                    const li = document.createElement("li");
                    li.className = "silence-item";
                    li.textContent = `${i + 1}) ${s.start.toFixed(2)}s - ${s.end.toFixed(2)}s`;
                    resSilence.appendChild(li);
                });
            } else {
                const li = document.createElement("li");
                li.textContent = "No silences detected";
                resSilence.appendChild(li);
            }

            resTotalSilence.textContent = data.total_silence.toFixed(2);

            // Show the result box
            resultBox.style.display = "block";
            statusDiv.innerHTML = "✅ Upload successful";

            // Show download link
            if (data.cleaned_file) {
                downloadBtn.href = `http://127.0.0.1:5000${data.cleaned_file}`;
                downloadBtn.style.display = "inline-block";
            }

        } catch (err) {
            console.error("Upload error:", err);
            statusDiv.innerHTML = `❌ Upload failed: ${err.message}`;
            resultBox.style.display = "none";
            downloadBtn.style.display = "none";
        }
    });
});
