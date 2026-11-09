<template>
    <footer>
    <div class="footer-content">

        <div class="footer-section">
            <h2>Trek<span>Mate</span></h2>
            <p>
                Discover breathtaking trekking destinations, book adventures,
                and create unforgettable memories with TrekMate.
            </p>
        </div>

        <div class="footer-section">
            <h3>Quick Links</h3>

            <ul>
                <li><a href="#">Home</a></li>
                <li><a href="#">Treks</a></li>
                <li><a href="#">About</a></li>
                <li><a href="#">Contact</a></li>
            </ul>
        </div>

        <div class="footer-section">
            <h3>Support</h3>

            <ul>
                <li><a href="#">FAQs</a></li>
                <li><a href="#">Privacy Policy</a></li>
                <li><a href="#">Terms & Conditions</a></li>
                <li><a href="#">Help Center</a></li>
            </ul>
        </div>

        <div class="footer-section">
            <h3>Contact</h3>

            <p>Email: support@trekmate.com</p>
            <p>Phone: +91 98765 43210</p>
            <p>Hyderabad, India</p>

            <div class="social-icons">
                <a href="#"><i class="bi bi-facebook"></i></a>
                <a href="#"><i class="bi bi-instagram"></i></a>
                <a href="#"><i class="bi bi-twitter-x"></i></a>
                <a href="#"><i class="bi bi-youtube"></i></a>
            </div>
        </div>

    </div>

    <div class="footer-bottom">
        <p>© 2026 TrekMate. All Rights Reserved.</p>
    </div>
</footer>
</template>

<style>
footer {
    background: #1f2937;
    color: #fff;
    padding: 60px 80px 20px;
}

.footer-content {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1.5fr;
    gap: 50px;
    margin-bottom: 40px;
}

.footer-section h2,
.footer-section h3 {
    margin-bottom: 20px;
}

.footer-section h2 span {
    color: #2ecc71;
}

.footer-section p {
    color: #cbd5e1;
    line-height: 1.8;
    margin-bottom: 10px;
}

.footer-section ul {
    list-style: none;
}

.footer-section li {
    margin-bottom: 12px;
}

.footer-section a {
    color: #cbd5e1;
    text-decoration: none;
    transition: .3s;
}

.footer-section a:hover {
    color: #2ecc71;
}

.social-icons {
    display: flex;
    gap: 18px;
    margin-top: 20px;
}

.social-icons a {
    font-size: 1.3rem;
}

.footer-bottom {
    padding-top: 20px;
    text-align: center;
    border-top: 1px solid #374151;
    color: #9ca3af;
}
</style>