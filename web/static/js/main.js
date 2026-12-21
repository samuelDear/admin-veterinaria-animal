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

  // Obtenemos el boton de la burger, el sidebar y el fondo oscuro
  const burguerMenu = document.getElementById("menuBurguer");
  const sidebarMenu = document.getElementById("sidebarMenu");
  const sidebarOverlay = document.getElementById("sidebarOverlay");

  // Deben existir ambos elementos, si no, no haremos nada
  if (burguerMenu && sidebarMenu) {
    burguerMenu.addEventListener("click", () => {
      // Si es pantalla pequena abrimos el menu encima, si no lo encogemos normal
      if (window.innerWidth <= 768) {
        sidebarMenu.classList.toggle("sidebarOpen");
        if (sidebarOverlay) {
          sidebarOverlay.classList.toggle("active");
        }
      } else {
        sidebarMenu.classList.toggle("sidebarCollapsed");
      }
    });
  }

  // Si tocan afuera del menu en movil, lo cerramos
  if (sidebarOverlay && sidebarMenu) {
    sidebarOverlay.addEventListener("click", () => {
      sidebarMenu.classList.remove("sidebarOpen");
      sidebarOverlay.classList.remove("active");
    });
  }

  // Pintamos en el sidebar la vista donde estamos parados ahorita
  const currentPath = window.location.pathname;
  const sidebarLinks = document.querySelectorAll(".sidebarItem");
  for (const link of sidebarLinks) {
    const href = link.getAttribute("href");
    if (
      href === currentPath ||
      (href !== "/home/" && currentPath.startsWith(href))
    ) {
      link.classList.add("active");
    }
  }

  // Modal de confirmacion para eliminar registros
  const deleteModal = document.getElementById("deleteModal");
  const deleteModalForm = document.getElementById("deleteModalForm");
  const deleteModalName = document.getElementById("deleteModalName");
  const closeDeleteModal = document.getElementById("closeDeleteModal");
  const deleteBtns = document.querySelectorAll(".deleteActionBtn");

  // Si existen todos, acoplamos la logic
  if (deleteModal && deleteModalForm && deleteModalName) {
    for (const btn of deleteBtns) {
      btn.addEventListener("click", () => {
        deleteModalForm.action = btn.getAttribute("data-delete-url");
        deleteModalName.textContent = btn.getAttribute("data-delete-name");
        deleteModal.classList.add("active");
      });
    }

    if (closeDeleteModal) {
      closeDeleteModal.addEventListener("click", () => {
        deleteModal.classList.remove("active");
      });
    }

    // Si tocan afuera del modal, lo cerramos
    deleteModal.addEventListener("click", (e) => {
      if (e.target === deleteModal) {
        deleteModal.classList.remove("active");
      }
    });

    // Evitamos que le den mil veces al boton de eliminar mientras carga
    deleteModalForm.addEventListener("submit", (e) => {
      const submitBtn = deleteModalForm.querySelector('button[type="submit"]');
      if (submitBtn) {
        if (submitBtn.disabled) {
          e.preventDefault();
          return;
        }
        submitBtn.disabled = true;
        submitBtn.textContent = "Eliminando...";
      }
      if (closeDeleteModal) {
        closeDeleteModal.disabled = true;
      }
    });
  }
};
