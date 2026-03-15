$(document).ready(function() {
    var $parallaxElements = $('.icons-for-parallax img');

    $(window).scroll(function() {
        var scrolled = $(window).scrollTop();

        $parallaxElements.each(function(index) {
            var speed = 0.15 * (index + 1);
            var yPos = scrolled * speed;
            $(this).css('top', yPos);
        });
    });
});

var $logo = $('.logo');
$(window).scroll(function() {
    var scrolled = $(window).scrollTop();
    $logo.css('top', scrolled * 0.2);
});
