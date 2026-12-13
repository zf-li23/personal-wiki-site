# AR(1) chain theta_t = 0.99 theta_{t-1} + eps_t, eps_t ~ N(0, 1 - 0.99^2); stationary distribution N(0, 1).
set.seed(0)
rho <- 0.99; T <- 1000
ar1 <- function(start) {
  x <- numeric(T + 1); x[1] <- start
  for (t in 2:(T + 1)) x[t] <- rho * x[t - 1] + rnorm(1, 0, sqrt(1 - rho^2))
  x
}
good <- ar1(rnorm(1))
bad <- ar1(100)
burn <- ceiling(log(0.02) / log(rho))   # E(theta_t | theta_0 = 100) < 2 from here on

par(mfrow = c(1, 2))
plot(0:T, good, type = "l", xlab = "iteration t", ylab = "theta", main = "Start drawn from N(0, 1)")
abline(h = c(-2, 2), col = "red")
plot(0:T, bad, type = "l", xlab = "iteration t", ylab = "theta", main = "Start at theta_0 = 100")
lines(0:T, 100 * rho^(0:T), lty = 2, col = "gray")
abline(h = c(-2, 2), col = "red")
abline(v = burn, lty = 3)
