<template>
  <div class="container">
    <header class="d-flex justify-content-center py-3">
      <nav aria-label="Main navigation">
        <ul class="nav nav-pills">
          <li class="nav-item">
            <RouterLink
              to="/"
              class="nav-link"
              active-class="active"
              exact-active-class="active"
            >
              Home
            </RouterLink>
          </li>

          <li class="nav-item">
            <RouterLink
              to="/about"
              class="nav-link"
              active-class="active"
            >
              About
            </RouterLink>
          </li>
        </ul>
      </nav>
    </header>

    <RouterView />
  </div>
</template>