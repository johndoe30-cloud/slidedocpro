window.DOCMASTER = {
  API_BASE: window.SITE_WORKER_API || "",
  WATERMARK_TEXT: window.SITE_WATERMARK || "SlideDocPro.com",
  currentUnlockToken: null,
  currentFileId: "file_" + Math.random().toString(36).slice(2, 10),

  async requestUnlock({ adSessionId = "", proKey = "" }) {
    const res = await fetch(`${this.API_BASE}/api/unlock-clean-export`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ adSessionId, proKey, fileId: this.currentFileId })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Unlock failed");
    this.currentUnlockToken = data.unlockToken;
    return data;
  },

  async verifyCleanExport() {
    if (!this.currentUnlockToken) return false;
    const res = await fetch(`${this.API_BASE}/api/verify-token`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ unlockToken: this.currentUnlockToken, fileId: this.currentFileId })
    });
    const data = await res.json();
    this.currentUnlockToken = null;
    return Boolean(data.valid);
  },

  openAdUnlockModal(onCleanExportCallback) {
    document.getElementById("ad-unlock-modal").classList.remove("hidden");
    window._pendingCleanExport = onCleanExportCallback;
  }
};