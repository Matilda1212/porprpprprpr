
document.addEventListener("DOMContentLoaded", () => {
    
    
    const themeToggleButton = document.getElementById("theme-toggle");
    
    
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark-mode");
        themeToggleButton.textContent = "Bytt til lys modus";
    }

    
    themeToggleButton.addEventListener("click", () => {
        document.body.classList.toggle("dark-mode");
        
      
        if (document.body.classList.contains("dark-mode")) {
            themeToggleButton.textContent = "Bytt til lys modus";
            localStorage.setItem("theme", "dark");
        } else {
            themeToggleButton.textContent = "Bytt til nattmodus";
            localStorage.setItem("theme", "light");
        }
    });
});               