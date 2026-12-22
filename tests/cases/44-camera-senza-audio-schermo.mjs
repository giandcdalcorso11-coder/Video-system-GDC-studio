import { withEnv } from "../lib.mjs";
export const name = "Camera Preview: «Continua senza audio» e «Tieni lo schermo acceso» sono collegati";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    await t.dash();
    const cam = await t.cam("camS", { name: "Campo 3", init: () => { localStorage.setItem("gdc.mode", JSON.stringify("pub")); } });
    cam.on("dialog", (d) => d.accept());
    t.check("la camera abbinata mostra la schermata di Grafica", await t.until(() => cam.evaluate(() => typeof CiakCam !== "undefined" && !!CiakCam.m)));
    t.check("le due azioni non sono più segnaposto", await cam.evaluate(() => ["continua-senza-audio", "tieni-schermo-acceso"].every((a) => typeof CiakCam.AZ[a] === "function" && !/non ancora disponibile/.test(String(CiakCam.AZ[a])))));
    // microfono negato: camera aperta ma l'audio manca
    await cam.evaluate(() => { stream = stream || { getTracks() { return []; }, getVideoTracks() { return []; }, getAudioTracks() { return []; } }; lastErr = "Microfono non disponibile: registro senza audio"; });
    t.check("con il microfono mancante la schermata 11 è nella fase «microfono»", await cam.evaluate(() => CiakCam.stato11().bind.fase === "microfono"));
    await cam.evaluate(() => CiakCam.AZ["continua-senza-audio"]());
    t.check("«Continua senza audio» fa passare alla fase «pronta»", await cam.evaluate(() => CiakCam.stato11().bind.fase === "pronta"));
    t.check("compare un avviso di conferma", await cam.evaluate(() => /senza audio/i.test((document.getElementById("pvAvviso") || {}).textContent || "")));
    await cam.evaluate(() => CiakCam.AZ["riprova-microfono"]());
    t.check("«Riprova con il microfono» azzera la scelta", await cam.evaluate(() => CiakCam.stato11().bind.fase === "microfono"));
    // schermo acceso
    await cam.evaluate(() => CiakCam.AZ["tieni-schermo-acceso"]());
    t.check("«Tieni lo schermo acceso» mostra sempre un esito all'utente", await t.until(() => cam.evaluate(() => /schermo/i.test((document.getElementById("pvAvviso") || {}).textContent || ""))));
    t.check("lo stato della camera espone «schermo-acceso» (si/no)", await cam.evaluate(() => /^(si|no)$/.test(CiakCam.stato12().bind["schermo-acceso"])));
    await cam.evaluate(() => { stream = null; lastErr = ""; });
  });
}
