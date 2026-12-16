window.onload = () => {
  console.log("holaa");

  const btnEye = document.getElementById("pwdshowBtn");

  const btnEyes = document.getElementsByClassName("pwdBtn");

  //console.log("btnEyes", btnEyes);

  if (btnEyes) {
    for (const btnEyeTmp of btnEyes) {
      // console.log("btnEyeTmpbtnEyeTmpbtnEyeTmp", btnEyeTmp);
      btnEyeTmp.addEventListener("click", (e) => {
        console.log("fue al boton");

        const wrapper = btnEyeTmp.closest(".passwordBox");
        const input = wrapper.querySelector("input");
        const eyeOpen = btnEyeTmp.querySelector("#showpwd");
        const eyeClosed = btnEyeTmp.querySelector("#hidepwd");

        //console.log("input", input);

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
  }

  // Obtenemos el boton de la burger
  burguerMenu = document.getElementById("menuBurguer");
  sidebarMenu = document.getElementById("sidebarMenu");

  console.log(burguerMenu);
  console.log(sidebarMenu);

  // Deben existir ambos elementos, si no, no haremos nada
  if (burguerMenu && sidebarMenu) {
    burguerMenu.addEventListener("click", () => {
      // Validamos que fue clickeado y ocultamos el sidebar, pero le damos un width: 0
      sidebarMenu.style.width = 0;
    });
  }
};
