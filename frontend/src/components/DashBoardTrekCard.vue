<template>

    <div class="dashboard-trek-card">

        <img
            src="../assets/images/070620-014-The-Tetons.jpg"
            alt="Trek"
        >

        <div class="card-content">

            <h3>
                {{ trek.name }}
            </h3>

            <p class="location">
                <i class="bi bi-geo-alt-fill"></i>
                {{ trek.location }}
            </p>

            <div class="card-details">

                <span>
                    <i class="bi bi-calendar3"></i>
                    {{ trek.start_date }}
                </span>

                <span>
                    <i class="bi bi-clock"></i>
                    {{ trek.duration }}
                </span>

            </div>

            <div class="card-bottom">

                <span>
                    {{ trek.participants }} Participants
                </span>

                <strong>
                    ₹{{ trek.price }}
                </strong>

            </div>

        </div>

    </div>

</template>


<script setup>

defineProps({

    trek: {
        type: Object,
        required: true
    }

})

</script>

<style scoped>
.dashboard-trek-card {
    background: white;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    width: 100%;
}

.dashboard-trek-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.12);
}


/* Trek Image */

.dashboard-trek-card img {
    width: 100%;
    height: 180px;
    object-fit: cover;
    display: block;
}


/* Card Content */

.card-content {
    padding: 18px;
}

.card-content h3 {
    margin: 0 0 8px;
    font-size: 20px;
    color: #26352c;
}


/* Location */

.location {
    margin: 0 0 16px;
    color: #6b7280;
    font-size: 14px;
}

.location i {
    color: #2ecc71;
    margin-right: 5px;
}


/* Details */

.card-details {
    display: flex;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 16px;
    color: #666;
    font-size: 13px;
}

.card-details span {
    display: flex;
    align-items: center;
    gap: 5px;
}

.card-details i {
    color: #2ecc71;
}


/* Bottom */

.card-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 14px;
    border-top: 1px solid #eeeeee;
}

.card-bottom span {
    color: #666;
    font-size: 13px;
}

.card-bottom strong {
    color: #26352c;
    font-size: 18px;
}


/* Responsive */

@media (max-width: 700px) {

    .dashboard-trek-card img {
        height: 160px;
    }

    .card-content {
        padding: 15px;
    }

    .card-details {
        flex-direction: column;
        align-items: flex-start;
    }

}
</style>