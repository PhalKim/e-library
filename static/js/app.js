"use strict";

// Show Django messages rendered as Bootstrap toasts.
document.querySelectorAll(".toast").forEach((element) => {
  bootstrap.Toast.getOrCreateInstance(element).show();
});
