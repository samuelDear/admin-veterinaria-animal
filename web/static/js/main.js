window.onload = () => {
  console.log("holaa");

  const btnEye = document.getElementById("pwdshowBtn");

  if (btnEye) {
    btnEye.addEventListener("click", (e) => {
      console.log("fue al boton");

      const wrapper = btnEye.closest(".passwordBox");
      const input = wrapper.querySelector("input");
      const eyeOpen = btnEye.querySelector("#showpwd");
      const eyeClosed = btnEye.querySelector("#hidepwd");

      if (input.type === "password") {
        input.type = "text";
        eyeOpen.style.display = "none";
        eyeClosed.style.display = "block";
      } else {
        input.type = "password";
        eyeOpen.style.display = "block";
        eyeClosed.style.display = "none";
      }
    });
  }
};
