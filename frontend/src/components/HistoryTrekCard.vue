
<template>
    <article class="history-trek-card">
        <div class="history-image">
            <img
                src="../assets/images/070620-014-The-Tetons.jpg"
                :alt="trek.trek_name"
            >
            <span
                class="history-status"
                :class="trek.history_status.toLowerCase()"
            >
                {{ trek.history_status }}
            </span>
        </div>

        <div class="history-content">
            <div class="history-title-row">
                <div>
                    <h2>{{ trek.trek_name }}</h2>
                    <p class="history-location">
                        <i class="bi bi-geo-alt-fill"></i>
                        {{ trek.location }}
                    </p>
                </div>
                <strong class="history-price">
                    ₹{{ trek.total_amount }}
                </strong>
            </div>

            <div class="history-details">
                <span>
                    <i class="bi bi-calendar-event"></i>
                    {{ trek.start_date }} – {{ trek.end_date }}
                </span>
                <span>
                    <i class="bi bi-clock"></i>
                    {{ trek.duration }} days
                </span>
                <span>
                    <i class="bi bi-people"></i>
                    {{ trek.participants }} participant(s)
                </span>
                <span>
                    <i class="bi bi-credit-card"></i>
                    {{ trek.payment_status }}
                </span>
            </div>

            <div class="history-footer">
                <span>
                    Booking #{{ trek.booking_id }}
                </span>
                <span>
                    Booked on {{ trek.booking_date }}
                </span>
            </div>
        </div>
    </article>
</template>

<script setup>
import fallbackImage from '@/assets/images/070620-014-The-Tetons.jpg'

defineProps({
    trek: {
        type: Object,
        required: true
    }
})
</script>


<style scoped>
.history-trek-card {
    display: grid;
    grid-template-columns: 230px minmax(0, 1fr);
    background: #fff;
    border: 1px solid #e5e7eb;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.04);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.history-trek-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.08);
}

.history-image {
    position: relative;
    min-height: 210px;
}

.history-image img {
    width: 100%;
    height: 100%;
    min-height: 210px;
    object-fit: cover;
    display: block;
}

.history-status {
    position: absolute;
    top: 12px;
    left: 12px;
    padding: 6px 11px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    background: #f3f4f6;
    color: #374151;
}

.history-status.completed {
    background: #dcfce7;
    color: #166534;
}

.history-status.ongoing {
    background: #dbeafe;
    color: #1d4ed8;
}

.history-status.upcoming {
    background: #fef3c7;
    color: #92400e;
}

.history-status.cancelled {
    background: #fee2e2;
    color: #b91c1c;
}

.history-content {
    min-width: 0;
    padding: 22px;
}

.history-title-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 16px;
}

.history-title-row h2 {
    margin: 0 0 8px;
    color: #1f2937;
    font-size: 21px;
}

.history-location {
    margin: 0;
    color: #6b7280;
    font-size: 14px;
}

.history-location i {
    color: #27845b;
    margin-right: 5px;
}

.history-price {
    color: #166534;
    font-size: 19px;
    white-space: nowrap;
}

.history-details {
    display: flex;
    flex-wrap: wrap;
    gap: 13px 22px;
    margin: 23px 0;
    color: #4b5563;
    font-size: 13px;
}

.history-details span {
    display: flex;
    align-items: center;
    gap: 7px;
}

.history-details i {
    color: #27845b;
}

.history-footer {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    padding-top: 15px;
    border-top: 1px solid #e5e7eb;
    color: #9ca3af;
    font-size: 12px;
}

@media (max-width: 650px) {
    .history-trek-card {
        grid-template-columns: 1fr;
    }

    .history-image,
    .history-image img {
        height: 200px;
        min-height: 200px;
    }

    .history-content {
        padding: 17px;
    }

    .history-title-row h2 {
        font-size: 18px;
    }

    .history-price {
        font-size: 16px;
    }
}
</style>
