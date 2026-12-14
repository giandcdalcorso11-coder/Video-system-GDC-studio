import { withEnv, sleep } from "../lib.mjs";
export const name = "Preview: camera abbinata (schermate di Grafica 11/12), freccia indietro e ritorno all'ingresso";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash(); await t.cam("camX");
    const cam = await t.cam("camP", { name: "Campo 9", init: () => { localStorage.setItem("gdc.mode", JSON.stringify("pub")); } });
    cam.on("dialog", (d) => d.accept());
    t.check("la camera abbinata in Preview mostra una schermata di Grafica (permessi o ripresa)", await t.until(() => cam.evaluate(() => typeof CiakCam !== "undefined" && !!CiakCam.m && /^(permessi|camera)$/.test(CiakCam.m.nome) && !!document.querySelector("#pubHome iframe")), 15000), await cam.evaluate(() => typeof CiakCam !== "undefined" && CiakCam.m ? CiakCam.m.nome : "nessuna"));
    t.check("c'è sempre il pulsante in basso a sinistra per tornare ad Avanzata", await cam.evaluate(() => !!document.getElementById("gdcBack")));
    t.check("la freccia 'indietro' è collegata (non è più un segnaposto)", await cam.evaluate(() => typeof CiakCam.AZ.indietro === "function" && !/non ancora disponibile/.test(String(CiakCam.AZ.indietro))));
    await Promise.all([cam.waitForEvent("load", { timeout: 20000 }).catch(() => {}), cam.evaluate(() => CiakCam.AZ.indietro())]);
    t.check("'indietro' lascia la sessione e riporta alla pagina d'ingresso della camera", await t.until(() => cam.evaluate(() => typeof pairing !== "undefined" && !pairing && !!document.getElementById("pubHome") && /Entra in una sessione/.test(document.getElementById("pubHome").textContent)), 20000));
    t.check("dall'ingresso si può andare alla regia ('Sono la regia') e tornare ad Avanzata", await cam.evaluate(() => !!document.getElementById("pubRegiaLink") && !!document.getElementById("gdcBack")));
  });
}
