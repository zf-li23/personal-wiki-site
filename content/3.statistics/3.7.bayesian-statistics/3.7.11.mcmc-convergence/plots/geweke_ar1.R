# Geweke diagnostic for AR(1) chains theta_t = rho theta_{t-1} + eps_t, eps_t ~ N(0, 1), theta_0 = 0.
library(coda)
set.seed(0)
rwalk <- function(n, theta0, rho) {
  x <- numeric(n); prev <- theta0
  for (t in 1:n) { prev <- rho * prev + rnorm(1); x[t] <- prev }
  x
}
par(mfrow = c(1, 3))
for (rho in c(0, 0.9, 0.99)) {
  chain <- mcmc(rwalk(1000, 0, rho))
  print(geweke.diag(chain))                 # first 10% vs last 50%
  geweke.plot(chain, nbins = 20, auto.layout = FALSE, main = sprintf("rho = %g", rho))
}
