/*
 * AUREL.OS
 * CRT effects controller
 * Reference: docs/ARCHITECTURE.md
 */

(() => {
    "use strict";

    const root = document.documentElement;
    const toggle = document.getElementById("crt-toggle");
    const control = document.getElementById("crt-control");
    const state = document.getElementById("crt-state");
    const storageKey = "aurel-os.crt";

    if (!toggle || !control || !state) {
        return;
    }

    function readPreference() {
        try {
            const saved = localStorage.getItem(storageKey);
            return saved !== "off";
        } catch {
            return true;
        }
    }

    function savePreference(enabled) {
        try {
            localStorage.setItem(
                storageKey,
                enabled ? "on" : "off"
            );
        } catch {
            // The current page remains functional without storage.
        }
    }

    function applyPreference(enabled) {
        root.dataset.crt = enabled ? "on" : "off";

        toggle.setAttribute(
            "aria-pressed",
            String(enabled)
        );

        state.textContent = enabled ? "ON" : "OFF";
    }

    toggle.addEventListener("click", () => {
        const enabled = root.dataset.crt !== "on";

        applyPreference(enabled);
        savePreference(enabled);
    });

    applyPreference(readPreference());
    control.hidden = false;
})();
