const {setGlobalOptions} = require("firebase-functions");
const {onCall} = require("firebase-functions/v2/https");
const {initializeApp} = require("firebase-admin/app");
const {getFirestore} = require("firebase-admin/firestore");

initializeApp();

setGlobalOptions({maxInstances: 10});

exports.getRegistrationSummary = onCall(async () => {
  const snapshot = await getFirestore().collection("registrations").get();

  const summary = {
    total: snapshot.size,
    pending: 0,
    confirmed: 0,
    cancelled: 0,
  };

  snapshot.forEach((document) => {
    const status = document.data().status;

    if (status === "Confirmed") {
      summary.confirmed++;
    } else if (status === "Cancelled") {
      summary.cancelled++;
    } else {
      summary.pending++;
    }
  });

  return summary;
});
