<template>

    <nav>
        <div class="logo">
            Trek<span>Mate</span>
        </div>

        <ul class="nav-links">
            <li><a href="#">Home</a></li>
            <li><a href="#">Treks</a></li>
            <li><a href="#">About</a></li>
            <li><a href="#">Contact</a></li>
        </ul>

        <div class="auth-buttons">
            <button class="login-btn" @click="emit('openLogin')">Login</button>
            <RouterLink to="/register" class="register-btn">Register</RouterLink>
        </div>
    </nav>
</template>

<script setup>
const emit=defineEmits([
    'openLogin'
])
</script>

<style scoped>


nav {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    padding: 25px 80px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    z-index: 100;
}

.logo {
    font-size: 2rem;
    font-weight: 700;
    color: #fff;
}

.logo span {
    color: #2ecc71;
}

.nav-links {
    display: flex;
    list-style: none;
    gap: 40px;
}

.nav-links a {
    color: #fff;
    text-decoration: none;
    font-weight: 500;
    transition: color .3s;
}

.nav-links a:hover {
    color: #2ecc71;
}

.auth-buttons {
    display: flex;
    gap: 15px;
}

.auth-buttons a {
    text-decoration: none;
    padding: 10px 22px;
    border-radius: 30px;
    transition: .3s;
}

.auth-buttons button {
    padding: 10px 22px;
    border-radius: 30px;
    cursor: pointer;
    transition: .3s;
    background: transparent;
    font-size: 1rem;
}

.login-btn {
    color: #fff;
    border: 1px solid #fff;
}

.login-btn:hover {
    background: #fff;
    color: #000;
}

.register-btn {
    background: #2ecc71;
    color: #fff;
}

.register-btn:hover {
    background: #27ae60;
}
</style>