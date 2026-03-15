var foldBtns = document.getElementsByClassName("fold-button");

for (var i = 0; i < foldBtns.length; i++) {
    foldBtns[i].addEventListener("click", function(e) {
        var post = e.target.parentElement;
        post.classList.toggle("folded");
        
        if (post.classList.contains("folded")) {
            e.target.textContent = "Развернуть";
        } else {
            e.target.textContent = "Свернуть";
        }
    });
}
