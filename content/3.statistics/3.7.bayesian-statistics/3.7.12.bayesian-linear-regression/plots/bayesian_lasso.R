# Bayesian lasso (Park and Casella's Gibbs sampler) for the Longley data, base R.
y <- longley$GNP.deflator - mean(longley$GNP.deflator)
X <- scale(longley[, -1])
n <- nrow(X); p <- ncol(X)
XtX <- crossprod(X); Xty <- crossprod(X, y)

rinvgauss <- function(m, shape) {                # Michael, Schucany and Haas (1976)
  nu <- rnorm(length(m))^2
  x <- m + m^2 * nu / (2 * shape) - m / (2 * shape) * sqrt(4 * m * shape * nu + m^2 * nu^2)
  ifelse(runif(length(m)) <= m / (m + x), x, m^2 / x)
}

blasso <- function(lam, iters = 4000, burn = 1000) {
  beta <- solve(XtX, Xty); sig2 <- 1; inv_tau2 <- rep(1, p)
  draws <- matrix(NA, iters - burn, p)
  for (it in 1:iters) {
    A <- XtX + diag(inv_tau2)
    R <- chol(A)
    beta <- solve(A, Xty) + sqrt(sig2) * backsolve(R, rnorm(p))
    resid <- y - X %*% beta
    sig2 <- (sum(resid^2) + sum(inv_tau2 * beta^2)) / 2 / rgamma(1, (n - 1 + p) / 2)
    inv_tau2 <- rinvgauss(sqrt(lam^2 * sig2 / beta^2), lam^2)
    if (it > burn) draws[it - burn, ] <- beta
  }
  draws
}

set.seed(0)
lams <- exp(seq(log(0.01), log(20), length.out = 14))
med <- t(sapply(lams, function(l) apply(blasso(l), 2, median)))
matplot(lams, med, type = "b", pch = 19, cex = 0.5, lty = 1, log = "x",
        xlab = "lambda", ylab = "posterior median of coefficient")
abline(h = 0)
legend("topright", legend = colnames(X), col = 1:6, lty = 1, cex = 0.8)
