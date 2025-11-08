function setPenColor(color) {
    fetch(`/set_color?color=${color}`)
}

function setBackground() {
    const overlay = document.getElementById('overlay')
    const select = document.getElementById('backgroundSelect').value

    if (select === 'solid') {
        overlay.style.backgroundImage = ''
        overlay.style.backgroundColor = 'rgba(255,255,255,0.85)'
    } else if (select === 'ruled') {
        overlay.style.backgroundImage = 'url(/static/backgrounds/ruled.png)'
        overlay.style.backgroundSize = 'cover'
    } else if (select === 'cartesian') {
        overlay.style.backgroundImage = 'url(/static/backgrounds/cartesian.png)'
        overlay.style.backgroundSize = 'cover'
    } else {
        overlay.style.background = 'transparent'
    }
}
