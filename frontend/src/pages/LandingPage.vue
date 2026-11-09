<template>
<header class="hero">
    <Navbar @openLogin="showLogin=true"/>
    <div class="hero-content">
        <p class="hero-tag">EXPERIENCE NATURE</p>
            
        <h1>
            Find Your Next<span>Mountain Adventure</span>
        </h1>
        <p class="hero-description">
            Discover breathtaking trekking destinations with expert guides,
            scenic trails and unforgettable experiences.
        </p>
            
        <div class="search-box">
            <input type="text" placeholder="Search destination...">
            <button>Explore</button>
            </div>
        </div>
</header>

<section class="why-us">
    <div class="section-header">
        <h2>Why Choose TrekMate?</h2>
        <p>Everything you need for a safe and unforgettable trekking experience.</p>
    </div>

    <div class="features">
        <div class="feature-card">
            <div class="feature-icon">🥾</div>
            <h3>Expert Guides</h3>
            <p>Certified trekking guides with years of mountain experience.</p>
        </div>

        <div class="feature-card">
            <div class="feature-icon">🛡️</div>
            <h3>Safe Adventures</h3>
            <p>Safety-first treks with proper equipment and emergency support.</p>
        </div>

        <div class="feature-card">
            <div class="feature-icon">📅</div>
            <h3>Easy Booking</h3>
            <p>Book your favorite trek in just a few clicks.</p>
        </div>

        <div class="feature-card">
            <div class="feature-icon">🌍</div>
            <h3>Top Destinations</h3>
            <p>Explore handpicked trekking routes across India.</p>
        </div>
    </div>
</section>

<section class="statistics">
    <div class="stat-box">
        <h2>150+</h2>
        <p>Treks</p>
    </div>

    <div class="stat-box">
        <h2>20K+</h2>
        <p>Happy Trekkers</p>
    </div>

    <div class="stat-box">
        <h2>300+</h2>
        <p>Expert Guides</p>
    </div>

    <div class="stat-box">
        <h2>4.9★</h2>
        <p>Average Rating</p>
    </div>
</section>


<Footer />
<LoginPage v-if="showLogin" @closeLogin="showLogin=false"/>


</template>

<script setup>
import Navbar from "@/components/Navbar.vue";
import TrekCard from "@/components/TrekCard.vue";
import Footer from "@/components/Footer.vue";
import LoginPage from "./LoginPage.vue";
import { ref } from 'vue';
const showLogin=ref(false);
</script>
<style scoped>

.hero {
    height: 100vh;
    background:
        linear-gradient(rgba(0,0,0,.45), rgba(0,0,0,.45)),
        url("../assets/images/070620-014-The-Tetons.jpg") center/cover no-repeat;
    position: relative;
}

.hero-content {
    width: 600px;
    color: #fff;
    position: absolute;
    top: 50%;
    left: 80px;
    transform: translateY(-50%);
}

.hero-tag {
    color: #2ecc71;
    letter-spacing: 4px;
    font-size: .9rem;
    margin-bottom: 20px;
}

.hero-content h1 {
    font-size: 4rem;
    line-height: 1.2;
    margin-bottom: 20px;
}

.hero-content h1 span {
    display: block;
}

.hero-description {
    font-size: 1.1rem;
    line-height: 1.8;
    color: #ddd;
    margin-bottom: 35px;
}

.search-box {
    width: 100%;
    display: flex;
}

.search-box input {
    flex: 1;
    padding: 16px 20px;
    border: none;
    outline: none;
    border-radius: 50px 0 0 50px;
    font-size: 1rem;
}

.search-box button {
    padding: 16px 30px;
    border: none;
    background: #2ecc71;
    color: #fff;
    cursor: pointer;
    border-radius: 0 50px 50px 0;
    transition: .3s;
}

.search-box button:hover {
    background: #27ae60;
}

.featured-treks {
    padding: 80px;
    background: #f8f9fa;
}

.section-header {
    text-align: center;
    margin-bottom: 50px;
}

.section-header h2 {
    font-size: 2.3rem;
    margin-bottom: 10px;
}

.section-header p {
    color: #666;
}

.trek-container {
    display: flex;
    justify-content: center;
    gap: 30px;
}

.why-us {
    padding: 80px;
    background: #fff;
}

.features {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 25px;
    margin-top: 50px;
}

.feature-card {
    padding: 35px 25px;
    text-align: center;
    border-radius: 15px;
    background: #f8f9fa;
    transition: .3s;
}

.feature-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 10px 25px rgba(0,0,0,.08);
}

.feature-icon {
    font-size: 3rem;
    margin-bottom: 20px;
}

.feature-card h3 {
    margin-bottom: 15px;
}

.feature-card p {
    color: #666;
    line-height: 1.6;
}

.statistics {
    padding: 80px;
    background: #288d52;
    color: white;
    display: flex;
    justify-content: space-evenly;
    text-align: center;
}

.stat-box h2 {
    font-size: 3rem;
    margin-bottom: 10px;
}

.stat-box p {
    font-size: 1.1rem;
    letter-spacing: 1px;
}

.stat-box i {
    font-size: 2rem;
    margin-bottom: 15px;
    display: block;
}

</style>

