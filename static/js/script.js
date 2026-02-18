console.log("Modern Web Application Loaded Successfully");

// Optional smooth scroll effect
document.querySelectorAll("a").forEach(anchor => {
    anchor.addEventListener("click", function (e) {
        e.preventDefault();
    });
});
