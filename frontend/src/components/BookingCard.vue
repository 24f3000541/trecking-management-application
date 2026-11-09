<template>

    <div class="booking-card">

        <div class="booking-image">

            <img
                src="../assets/images/070620-014-The-Tetons.jpg"
            >

            <span
                class="status"
                :class="booking.status === 'BOOKED'
                    ? 'confirmed'
                    : 'cancelled'"
            >
                {{ booking.status }}
            </span>

        </div>


        <div class="booking-content">

            <h2>{{ booking.trek_name }}</h2>

            <p class="location">
                <i class="bi bi-geo-alt-fill"></i>
                {{ booking.location }}
            </p>


            <div class="details">

                <span>
                    <i class="bi bi-calendar3"></i>
                    {{ booking.start_date }}
                    → {{ booking.end_date }}
                </span>

                <span>
                    <i class="bi bi-signpost"></i>
                    {{ booking.difficulty }}
                </span>

                <span>
                    <i class="bi bi-clock"></i>
                    {{ booking.duration }}
                </span>

                <span>
                    <i class="bi bi-people"></i>
                    {{ booking.participants }} Participants
                </span>

            </div>


            <div class="booking-bottom">

                <div class="booking-info">

                    <p>
                        <strong>Total Amount:</strong>
                        ₹{{ booking.total_amount }}
                    </p>

                    <p>
                        <strong>Payment:</strong>
                        {{ booking.payment_status }}
                    </p>

                    <p>
                        <strong>Booked On:</strong>
                        {{ booking.booking_date }}
                    </p>

                </div>


                <button
                    v-if="booking.status === 'BOOKED'"
                    class="cancel-btn"
                    @click="cancelBooking"
                >
                    Cancel Booking
                </button>

            </div>

        </div>

    </div>

</template>


<script setup>

import api from '@/services/api'

const props = defineProps({

    booking: {
        type: Object,
        required: true
    }

})


const cancelBooking = async () => {

    const confirmed = confirm(
        "Are you sure you want to cancel this booking?"
    )

    if (!confirmed) {
        return
    }

    try {

        const response = await api.patch(
            `/user/bookings/${props.booking.id}/cancel`
        )

        alert(
            response.data.message ||
            "Booking cancelled successfully"
        )

        window.location.reload()

    } catch (error) {

        console.error(error)

        alert(
            error.response?.data?.message ||
            "Unable to cancel booking"
        )

    }

}

</script>
    
<style scoped>
    
    .booking-card {
    display: flex;
    background: white;
    border-radius: 16px;
    overflow: hidden;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.08);
    transition: 0.3s ease;
}

.booking-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
}


/* Image */

.booking-image {
    width: 280px;
    min-width: 280px;
    position: relative;
}

.booking-image img {
    width: 100%;
    height: 100%;
    min-height: 260px;
    object-fit: cover;
}


/* Status */

.status {
    position: absolute;
    top: 15px;
    right: 15px;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

.status.confirmed {
    background: #e4f5ea;
    color: #2f6b4f;
}

.status.cancelled {
    background: #fde8e7;
    color: #c0392b;
}


/* Content */

.booking-content {
    flex: 1;
    padding: 25px 30px;
}

.booking-content h2 {
    margin: 0 0 8px;
    color: #26352c;
    font-size: 25px;
}


/* Location */

.location {
    color: #666;
    margin: 0 0 22px;
    font-size: 15px;
}

.location i {
    color: #2f6b4f;
    margin-right: 5px;
}


/* Trek details */

.details {
    display: flex;
    flex-wrap: wrap;
    gap: 18px;
    padding-bottom: 22px;
    border-bottom: 1px solid #eee;
}

.details span {
    display: flex;
    align-items: center;
    gap: 7px;
    color: #555;
    font-size: 14px;
}

.details i {
    color: #2f6b4f;
    font-size: 16px;
}


/* Bottom section */

.booking-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 25px;
    padding-top: 20px;
}

.booking-info {
    display: flex;
    flex-direction: column;
    gap: 7px;
}

.booking-info p {
    margin: 0;
    color: #666;
    font-size: 14px;
}

.booking-info strong {
    color: #333;
}


/* Cancel button */

.cancel-btn {
    padding: 11px 22px;
    border: none;
    border-radius: 8px;
    background: #c0392b;
    color: white;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    transition: 0.3s ease;
}

.cancel-btn:hover {
    background: #a93226;
    transform: translateY(-2px);
}

.cancel-btn:active {
    transform: translateY(0);
}


/* Responsive */

@media (max-width: 800px) {

    .booking-card {
        flex-direction: column;
    }

    .booking-image {
        width: 100%;
        min-width: 100%;
        height: 230px;
    }

    .booking-image img {
        min-height: 230px;
    }

    .booking-content {
        padding: 22px;
    }

    .booking-bottom {
        flex-direction: column;
        align-items: flex-start;
    }

    .cancel-btn {
        width: 100%;
    }

}


@media (max-width: 500px) {

    .details {
        flex-direction: column;
        gap: 12px;
    }

    .booking-content h2 {
        font-size: 21px;
    }

}
</style>