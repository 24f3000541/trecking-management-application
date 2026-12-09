<template>
    <div class="bookings-page">
  
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <p class="eyebrow">BOOKING MANAGEMENT</p>
          <h1>All Bookings</h1>
          <p class="subtitle">
            View and manage the booking records of all registered trekkers.
          </p>
        </div>
  
        <button
          type="button"
          class="primary-button"
          :disabled="loading"
          @click="loadBookings"
        >
          <i class="bi bi-arrow-clockwise"></i>
          Refresh
        </button>
      </header>
  
      <!-- Error Message -->
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle-fill"></i>
        <span>{{ error }}</span>
  
        <button type="button" @click="loadBookings">
          Retry
        </button>
      </div>
  
      <!-- Booking Statistics -->
      <section class="stats-grid">
  
        <div class="stat-card">
          <div class="stat-icon total-icon">
            <i class="bi bi-ticket-perforated"></i>
          </div>
  
          <div>
            <p>Total Bookings</p>
            <h2>{{ summary.total_bookings }}</h2>
          </div>
        </div>
  
        <div class="stat-card">
          <div class="stat-icon booked-icon">
            <i class="bi bi-check-circle"></i>
          </div>
  
          <div>
            <p>Booked</p>
            <h2>{{ summary.booked }}</h2>
          </div>
        </div>
  
        <div class="stat-card">
          <div class="stat-icon cancelled-icon">
            <i class="bi bi-x-circle"></i>
          </div>
  
          <div>
            <p>Cancelled</p>
            <h2>{{ summary.cancelled }}</h2>
          </div>
        </div>
  
        <div class="stat-card">
          <div class="stat-icon completed-icon">
            <i class="bi bi-flag"></i>
          </div>
  
          <div>
            <p>Completed</p>
            <h2>{{ summary.completed }}</h2>
          </div>
        </div>
  
      </section>
  
      <!-- Booking List -->
      <section class="list-card">
  
        <div class="section-header">
          <div>
            <h2>Booking Records</h2>
            <p>
              All bookings, including cancelled and completed records.
            </p>
          </div>
  
          <span class="count-badge">
            {{ loading ? 'Loading...' : `${pagination.total} bookings` }}
          </span>
        </div>
  
        <!-- Search and Filters -->
        <div class="filter-bar">
  
          <div class="search-box">
            <i class="bi bi-search"></i>
  
            <input
              v-model.trim="searchInput"
              type="text"
              placeholder="Search booking ID, user, email or trek..."
              @keyup.enter="applyFilters"
            />
          </div>
  
          <select
            v-model="statusFilter"
            class="status-filter"
            @change="applyFilters"
          >
            <option value="">All Booking Statuses</option>
            <option value="BOOKED">Booked</option>
            <option value="CANCELLED">Cancelled</option>
            <option value="COMPLETED">Completed</option>
          </select>
  
          <button
            type="button"
            class="primary-button search-button"
            @click="applyFilters"
          >
            Search
          </button>
  
          <button
            v-if="searchInput || statusFilter"
            type="button"
            class="secondary-button"
            @click="clearFilters"
          >
            Clear
          </button>
  
        </div>
  
        <!-- Loading State -->
        <div v-if="loading" class="empty-state">
          <i class="bi bi-arrow-repeat loading-icon"></i>
          <p>Loading booking records...</p>
        </div>
  
        <!-- Empty State -->
        <div
          v-else-if="!bookings.length && !error"
          class="empty-state"
        >
          <i class="bi bi-ticket-perforated"></i>
          <h3>No bookings found</h3>
          <p>
            There are no booking records matching your search.
          </p>
        </div>
  
        <!-- Bookings Table -->
        <div v-else-if="bookings.length" class="table-wrapper">
  
          <table class="bookings-table">
            <thead>
              <tr>
                <th>Booking</th>
                <th>Trek</th>
                <th>User</th>
                <th>Booking Date</th>
                <th>Participants</th>
                <th>Amount</th>
                <th>Status</th>
                <th>Payment</th>
                <th>Details</th>
              </tr>
            </thead>
  
            <tbody>
              <tr
                v-for="booking in bookings"
                :key="booking.id"
              >
  
                <!-- Booking ID -->
                <td>
                  <span class="booking-id">
                    #{{ booking.id }}
                  </span>
                  <small class="booking-subtitle">
                    {{ booking.user ? `User ID: ${booking.user.id}` : 'User unavailable' }}
                  </small>
                </td>
  
                <!-- Trek Details -->
                <td>
                  <div class="trek-cell">
                    <span class="trek-name">
                      {{ booking.trek?.name || 'Trek unavailable' }}
                    </span>
  
                    <small class="booking-subtitle">
                      <i class="bi bi-geo-alt"></i>
                      {{ booking.trek?.location || '—' }}
                    </small>
                  </div>
                </td>
  
                <!-- User Details -->
                <td>
                  <div class="user-cell">
                    <span class="user-name">
                      {{ booking.user?.username || 'User unavailable' }}
                    </span>
  
                    <small class="booking-subtitle">
                      {{ booking.user?.email || '—' }}
                    </small>
                  </div>
                </td>
  
                <!-- Booking Date -->
                <td>
                  {{ formatDateTime(booking.booking_date) }}
                </td>
  
                <!-- Participants -->
                <td>
                  <span class="participants-count">
                    <i class="bi bi-people"></i>
                    {{ booking.participants ?? 1 }}
                  </span>
                </td>
  
                <!-- Amount -->
                <td>
                  <strong class="amount">
                    {{ formatPrice(booking.total_amount) }}
                  </strong>
                </td>
  
                <!-- Booking Status -->
                <td>
                  <span
                    class="status-badge"
                    :class="statusClass(booking.status)"
                  >
                    {{ booking.status || 'UNKNOWN' }}
                  </span>
                </td>
  
                <!-- Payment Status -->
                <td>
                  <span
                    class="payment-badge"
                    :class="paymentClass(booking.payment_status)"
                  >
                    {{ booking.payment_status || '—' }}
                  </span>
                </td>
  
                <!-- View Details -->
                <td>
                  <button
                    type="button"
                    class="view-button"
                    @click="viewBooking(booking)"
                  >
                    <i class="bi bi-eye"></i>
                    View
                  </button>
                </td>
  
              </tr>
            </tbody>
          </table>
  
        </div>
  
        <!-- Pagination -->
        <div
          v-if="!loading && pagination.total > 0"
          class="pagination-section"
        >
          <p>
            Showing
            {{ (pagination.page - 1) * pagination.per_page + 1 }}
            to
            {{ Math.min(pagination.page * pagination.per_page, pagination.total) }}
            of {{ pagination.total }} bookings
          </p>
  
          <div class="pagination-controls">
  
            <button
              type="button"
              class="page-button"
              :disabled="pagination.page <= 1"
              @click="changePage(pagination.page - 1)"
            >
              <i class="bi bi-chevron-left"></i>
              Previous
            </button>
  
            <span class="page-number">
              Page {{ pagination.page }} of {{ pagination.pages }}
            </span>
  
            <button
              type="button"
              class="page-button"
              :disabled="pagination.page >= pagination.pages"
              @click="changePage(pagination.page + 1)"
            >
              Next
              <i class="bi bi-chevron-right"></i>
            </button>
  
          </div>
        </div>
  
      </section>
  
      <!-- Booking Details Modal -->
      <div
        v-if="selectedBooking"
        class="modal-overlay"
        @click.self="selectedBooking = null"
      >
        <section
          class="details-modal"
          role="dialog"
          aria-modal="true"
          aria-labelledby="booking-modal-title"
        >
  
          <header class="modal-header">
            <div>
              <p class="modal-eyebrow">BOOKING INFORMATION</p>
              <h2 id="booking-modal-title">
                Booking #{{ selectedBooking.id }}
              </h2>
            </div>
  
            <button
              type="button"
              class="modal-close"
              aria-label="Close booking details"
              @click="selectedBooking = null"
            >
              <i class="bi bi-x-lg"></i>
            </button>
          </header>
  
          <div class="modal-body">
  
            <div class="detail-section">
              <h3>
                <i class="bi bi-person"></i>
                Trekker Details
              </h3>
  
              <div class="detail-grid">
                <div class="detail-item">
                  <span>User ID</span>
                  <strong>{{ selectedBooking.user?.id ?? '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Username</span>
                  <strong>{{ selectedBooking.user?.username || '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Email</span>
                  <strong>{{ selectedBooking.user?.email || '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Phone</span>
                  <strong>{{ selectedBooking.user?.phone || '—' }}</strong>
                </div>
              </div>
            </div>
  
            <div class="detail-section">
              <h3>
                <i class="bi bi-map"></i>
                Trek Details
              </h3>
  
              <div class="detail-grid">
                <div class="detail-item">
                  <span>Trek ID</span>
                  <strong>{{ selectedBooking.trek?.id ?? '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Trek Name</span>
                  <strong>{{ selectedBooking.trek?.name || '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Location</span>
                  <strong>{{ selectedBooking.trek?.location || '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Difficulty</span>
                  <strong>{{ selectedBooking.trek?.difficulty || '—' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Start Date</span>
                  <strong>{{ formatDate(selectedBooking.trek?.start_date) }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>End Date</span>
                  <strong>{{ formatDate(selectedBooking.trek?.end_date) }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Assigned Staff</span>
                  <strong>{{ selectedBooking.trek?.assigned_staff || 'Not Assigned' }}</strong>
                </div>
              </div>
            </div>
  
            <div class="detail-section">
              <h3>
                <i class="bi bi-ticket-perforated"></i>
                Booking Details
              </h3>
  
              <div class="detail-grid">
                <div class="detail-item">
                  <span>Booking Date</span>
                  <strong>{{ formatDateTime(selectedBooking.booking_date) }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Participants</span>
                  <strong>{{ selectedBooking.participants ?? 1 }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Total Amount</span>
                  <strong>{{ formatPrice(selectedBooking.total_amount) }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Booking Status</span>
                  <strong>{{ selectedBooking.status || 'UNKNOWN' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Payment Status</span>
                  <strong>{{ selectedBooking.payment_status || '—' }}</strong>
                </div>
              </div>
            </div>
  
          </div>
  
          <footer class="modal-footer">
            <button
              type="button"
              class="secondary-button"
              @click="selectedBooking = null"
            >
              Close
            </button>
          </footer>
  
        </section>
      </div>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, onMounted } from 'vue'
  import api from '@/services/api'
  
  
  // Booking data
  const bookings = ref([])
  
  
  // Page states
  const loading = ref(true)
  const error = ref('')
  
  
  // Search and filters
  const searchInput = ref('')
  const appliedSearch = ref('')
  const statusFilter = ref('')
  
  
  // Pagination
  const pagination = ref({
    page: 1,
    per_page: 10,
    total: 0,
    pages: 1
  })
  
  
  // Booking statistics
  const summary = ref({
    total_bookings: 0,
    booked: 0,
    cancelled: 0,
    completed: 0,
    total_participants: 0
  })
  
  
  // Selected booking for details modal
  const selectedBooking = ref(null)
  
  
  // Load all bookings from backend
  async function loadBookings() {
    loading.value = true
    error.value = ''
  
    try {
      const response = await api.get('/admin/bookings', {
        params: {
          page: pagination.value.page,
          per_page: pagination.value.per_page,
          search: appliedSearch.value || undefined,
          status: statusFilter.value || undefined
        }
      })
  
      const data = response.data
  
      if (!Array.isArray(data.bookings)) {
        throw new Error('The server returned an invalid booking list.')
      }
  
      bookings.value = data.bookings
  
      summary.value = data.summary || {
        total_bookings: 0,
        booked: 0,
        cancelled: 0,
        completed: 0,
        total_participants: 0
      }
  
      pagination.value = {
        page: data.pagination?.page || 1,
        per_page: data.pagination?.per_page || 10,
        total: data.pagination?.total || 0,
        pages: Math.max(data.pagination?.pages || 1, 1)
      }
  
    } catch (err) {
      console.error('Error loading bookings:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load booking records. Please try again.'
  
      bookings.value = []
  
    } finally {
      loading.value = false
    }
  }
  
  
  // Apply search and status filters
  function applyFilters() {
    appliedSearch.value = searchInput.value.trim()
    pagination.value.page = 1
  
    loadBookings()
  }
  
  
  // Clear search and filters
  function clearFilters() {
    searchInput.value = ''
    appliedSearch.value = ''
    statusFilter.value = ''
    pagination.value.page = 1
  
    loadBookings()
  }
  
  
  // Change pagination page
  function changePage(newPage) {
    if (
      newPage < 1 ||
      newPage > pagination.value.pages ||
      newPage === pagination.value.page
    ) {
      return
    }
  
    pagination.value.page = newPage
    loadBookings()
  }
  
  
  // Open booking details modal
  function viewBooking(booking) {
    selectedBooking.value = booking
  }
  
  
  // Format date
  function formatDate(value) {
    if (!value) return '—'
  
    const parts = String(value).slice(0, 10).split('-')
  
    if (parts.length !== 3) return value
  
    return `${parts[2]}/${parts[1]}/${parts[0]}`
  }
  
  
  // Format date and time
  function formatDateTime(value) {
    if (!value) return '—'
  
    const date = new Date(value)
  
    if (Number.isNaN(date.getTime())) {
      return value
    }
  
    return date.toLocaleString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }
  
  
  // Format price
  function formatPrice(value) {
    const amount = Number(value)
  
    if (!Number.isFinite(amount)) return '—'
  
    return `₹${amount.toLocaleString('en-IN', {
      minimumFractionDigits: 0,
      maximumFractionDigits: 2
    })}`
  }
  
  
  // Booking status CSS class
  function statusClass(value) {
    return String(value || 'unknown')
      .toLowerCase()
      .replaceAll(' ', '-')
  }
  
  
  // Payment status CSS class
  function paymentClass(value) {
    return String(value || 'unknown')
      .toLowerCase()
      .replaceAll(' ', '-')
  }
  
  
  // Initial page load
  onMounted(() => {
    loadBookings()
  })
  </script>
  
  
  <style scoped>
  .bookings-page {
    min-height: 100%;
    padding: 32px;
    background: #f8fafc;
  }
  
  
  /* Page Header */
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 28px;
  }
  
  .eyebrow {
    margin: 0 0 8px;
    color: #16a34a;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.4px;
  }
  
  .page-header h1 {
    margin: 0;
    color: #111827;
    font-size: 30px;
    font-weight: 750;
  }
  
  .subtitle {
    margin: 9px 0 0;
    color: #6b7280;
    font-size: 14px;
  }
  
  
  /* Buttons */
  .primary-button,
  .secondary-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 9px;
    padding: 11px 16px;
    border-radius: 9px;
    font: inherit;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .primary-button {
    border: 1px solid #22c55e;
    background: #22c55e;
    color: #fff;
  }
  
  .primary-button:hover:not(:disabled) {
    background: #16a34a;
    border-color: #16a34a;
  }
  
  .secondary-button {
    border: 1px solid #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .secondary-button:hover:not(:disabled) {
    background: #f3f4f6;
  }
  
  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  
  
  /* Error Message */
  .error-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 22px;
    padding: 13px 16px;
    border: 1px solid #fecaca;
    border-radius: 9px;
    background: #fef2f2;
    color: #b91c1c;
    font-size: 14px;
  }
  
  .error-message span {
    flex: 1;
  }
  
  .error-message button {
    border: none;
    background: transparent;
    color: #991b1b;
    font-weight: 700;
    cursor: pointer;
  }
  
  
  /* Statistics */
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 18px;
    margin-bottom: 25px;
  }
  
  .stat-card {
    display: flex;
    align-items: center;
    gap: 16px;
    min-width: 0;
    padding: 21px;
    border: 1px solid #e5e7eb;
    border-radius: 13px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .stat-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 48px;
    height: 48px;
    border-radius: 11px;
    font-size: 21px;
  }
  
  .total-icon {
    background: #eff6ff;
    color: #2563eb;
  }
  
  .booked-icon {
    background: #dcfce7;
    color: #15803d;
  }
  
  .cancelled-icon {
    background: #fee2e2;
    color: #dc2626;
  }
  
  .completed-icon {
    background: #f3e8ff;
    color: #9333ea;
  }
  
  .stat-card p {
    margin: 0 0 5px;
    color: #6b7280;
    font-size: 13px;
    font-weight: 500;
  }
  
  .stat-card h2 {
    margin: 0;
    color: #111827;
    font-size: 25px;
    font-weight: 750;
  }
  
  
  /* Main List Card */
  .list-card {
    margin-bottom: 25px;
    padding: 25px;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-bottom: 22px;
  }
  
  .section-header h2 {
    margin: 0;
    color: #111827;
    font-size: 19px;
    font-weight: 700;
  }
  
  .section-header p {
    margin: 7px 0 0;
    color: #6b7280;
    font-size: 13px;
  }
  
  .count-badge {
    padding: 7px 11px;
    border-radius: 20px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 12px;
    font-weight: 700;
  }
  
  
  /* Search and Filters */
  .filter-bar {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 22px;
  }
  
  .search-box {
    display: flex;
    align-items: center;
    flex: 1;
    min-width: 230px;
    gap: 10px;
    padding: 0 13px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #9ca3af;
  }
  
  .search-box:focus-within {
    border-color: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  }
  
  .search-box input {
    width: 100%;
    min-height: 43px;
    border: none;
    outline: none;
    background: transparent;
    color: #111827;
    font: inherit;
    font-size: 13px;
  }
  
  .status-filter {
    min-height: 45px;
    padding: 9px 12px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font: inherit;
    font-size: 13px;
  }
  
  .search-button {
    min-height: 45px;
  }
  
  
  /* Table */
  .table-wrapper {
    width: 100%;
    overflow-x: auto;
  }
  
  .bookings-table {
    width: 100%;
    min-width: 1050px;
    border-collapse: collapse;
    text-align: left;
  }
  
  .bookings-table thead {
    background: #f9fafb;
  }
  
  .bookings-table th {
    padding: 14px 13px;
    border-bottom: 1px solid #e5e7eb;
    color: #6b7280;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    white-space: nowrap;
  }
  
  .bookings-table td {
    padding: 15px 13px;
    border-bottom: 1px solid #f1f5f9;
    color: #374151;
    font-size: 13px;
    vertical-align: middle;
  }
  
  .bookings-table tbody tr:hover {
    background: #fafafa;
  }
  
  .booking-id {
    display: block;
    color: #111827;
    font-size: 14px;
    font-weight: 750;
  }
  
  .booking-subtitle {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 11px;
    line-height: 1.5;
  }
  
  .trek-name,
  .user-name {
    display: block;
    color: #111827;
    font-weight: 650;
  }
  
  .participants-count {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: #374151;
    font-weight: 600;
  }
  
  .amount {
    color: #111827;
    white-space: nowrap;
  }
  
  
  /* Status Badges */
  .status-badge,
  .payment-badge {
    display: inline-block;
    padding: 6px 9px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 750;
    text-transform: uppercase;
    white-space: nowrap;
  }
  
  .status-badge.booked {
    background: #dcfce7;
    color: #15803d;
  }
  
  .status-badge.cancelled {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .status-badge.completed {
    background: #f3e8ff;
    color: #7e22ce;
  }
  
  .status-badge.unknown {
    background: #f3f4f6;
    color: #4b5563;
  }
  
  .payment-badge.paid {
    background: #dcfce7;
    color: #15803d;
  }
  
  .payment-badge.pending {
    background: #fef3c7;
    color: #92400e;
  }
  
  .payment-badge.failed {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .payment-badge.refunded {
    background: #e0e7ff;
    color: #3730a3;
  }
  
  .payment-badge.unknown {
    background: #f3f4f6;
    color: #4b5563;
  }
  
  
  /* View Button */
  .view-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 8px 11px;
    border: 1px solid #d1d5db;
    border-radius: 7px;
    background: #fff;
    color: #374151;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .view-button:hover {
    border-color: #22c55e;
    background: #f0fdf4;
    color: #15803d;
  }
  
  
  /* Loading and Empty States */
  .empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 220px;
    padding: 30px;
    color: #9ca3af;
    text-align: center;
  }
  
  .empty-state > i {
    margin-bottom: 12px;
    font-size: 35px;
  }
  
  .empty-state h3 {
    margin: 0;
    color: #374151;
    font-size: 16px;
  }
  
  .empty-state p {
    margin: 7px 0 0;
    font-size: 13px;
  }
  
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  
  /* Pagination */
  .pagination-section {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 20px;
    padding-top: 18px;
    border-top: 1px solid #e5e7eb;
  }
  
  .pagination-section p {
    margin: 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .pagination-controls {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  
  .page-button {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 8px 11px;
    border: 1px solid #d1d5db;
    border-radius: 7px;
    background: #fff;
    color: #374151;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }
  
  .page-button:hover:not(:disabled) {
    border-color: #22c55e;
    color: #15803d;
  }
  
  .page-number {
    color: #6b7280;
    font-size: 12px;
    white-space: nowrap;
  }
  
  
  /* Booking Details Modal */
  .modal-overlay {
    position: fixed;
    inset: 0;
    z-index: 1000;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow-y: auto;
    padding: 25px;
    background: rgba(15, 23, 42, 0.55);
  }
  
  .details-modal {
    width: 100%;
    max-width: 700px;
    max-height: 90vh;
    overflow-y: auto;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
  }
  
  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 15px;
    padding: 23px 25px;
    border-bottom: 1px solid #e5e7eb;
  }
  
  .modal-eyebrow {
    margin: 0 0 6px;
    color: #16a34a;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
  }
  
  .modal-header h2 {
    margin: 0;
    color: #111827;
    font-size: 21px;
    font-weight: 750;
  }
  
  .modal-close {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 34px;
    height: 34px;
    border: none;
    border-radius: 8px;
    background: #f3f4f6;
    color: #6b7280;
    cursor: pointer;
  }
  
  .modal-close:hover {
    background: #e5e7eb;
    color: #111827;
  }
  
  .modal-body {
    padding: 22px 25px;
  }
  
  .detail-section {
    margin-bottom: 23px;
  }
  
  .detail-section:last-child {
    margin-bottom: 0;
  }
  
  .detail-section h3 {
    display: flex;
    align-items: center;
    gap: 9px;
    margin: 0 0 15px;
    color: #111827;
    font-size: 14px;
    font-weight: 750;
  }
  
  .detail-section h3 i {
    color: #16a34a;
  }
  
  .detail-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 13px;
  }
  
  .detail-item {
    display: flex;
    flex-direction: column;
    gap: 5px;
    min-width: 0;
    padding: 12px;
    border: 1px solid #f1f5f9;
    border-radius: 8px;
    background: #fafafa;
  }
  
  .detail-item span {
    color: #9ca3af;
    font-size: 11px;
  }
  
  .detail-item strong {
    overflow-wrap: anywhere;
    color: #374151;
    font-size: 13px;
    font-weight: 650;
  }
  
  .modal-footer {
    display: flex;
    justify-content: flex-end;
    padding: 15px 25px;
    border-top: 1px solid #e5e7eb;
  }
  
  
  /* Responsive */
  @media (max-width: 1000px) {
    .stats-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  
  @media (max-width: 650px) {
    .bookings-page {
      padding: 18px;
    }
  
    .page-header h1 {
      font-size: 25px;
    }
  
    .stats-grid {
      grid-template-columns: 1fr;
    }
  
    .list-card {
      padding: 17px;
    }
  
    .filter-bar {
      align-items: stretch;
    }
  
    .search-box {
      flex-basis: 100%;
    }
  
    .status-filter,
    .search-button,
    .filter-bar .secondary-button {
      flex: 1;
    }
  
    .pagination-section {
      align-items: flex-start;
      flex-direction: column;
    }
  
    .detail-grid {
      grid-template-columns: 1fr;
    }
  
    .modal-overlay {
      align-items: flex-start;
      padding: 12px;
    }
  
    .details-modal {
      max-height: 95vh;
    }
  
    .modal-header,
    .modal-body {
      padding: 18px;
    }
  }
  </style>