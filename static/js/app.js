// Sélection de la zone de contenu
const mainContent = document.getElementById("mainContent");

// Gestion du clic sur les labels du menu (chargement dynamique)
document.querySelectorAll(".label[data-key]").forEach(label => {
    label.addEventListener("click", () => {
        const key = label.dataset.key;

        // Charge le fichier HTML correspondant
        fetch(`/static/content/${key}.html`)
            .then(response => response.text())
            .then(html => {
                mainContent.innerHTML = html;
                window.scrollTo({ top: 0, behavior: "smooth" });

                // Réactive les formulaires dynamiques si besoin
                activerFormulaires();
            })
            .catch(() => {
                mainContent.innerHTML = "<p>Erreur lors du chargement du contenu.</p>";
            });
    });
});

// Fonction pour gérer les formulaires dynamiques
function activerFormulaires() {
    document.querySelectorAll("form").forEach(form => {

        // Si le formulaire a data-no-ajax="true" → on le laisse faire un vrai POST
        if (form.dataset.noAjax === "true") {
            return;
        }

        // Zone prévue pour gérer des formulaires AJAX si besoin
    });
}

// Charger la page d'accueil au démarrage
fetch('/static/content/home.html')
    .then(response => response.text())
    .then(html => {
        mainContent.innerHTML = html;
        activerFormulaires();
    });

// === BOUTON ACCUEIL ===
// On attend que le DOM soit prêt pour être sûr que #goHome existe
document.addEventListener("DOMContentLoaded", () => {
    const homeBtn = document.getElementById("goHome");
    if (homeBtn) {
        homeBtn.addEventListener("click", () => {
            window.location.href = "/";
        });
    }
});

// Active les formulaires déjà présents au chargement initial
activerFormulaires();
