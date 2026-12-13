# Ridge trace for the Longley data with MASS::lm.ridge (predictors scaled internally).
library(MASS)
gs <- seq(from = 0, to = 0.1, by = 0.0001)
m <- lm.ridge(GNP.deflator ~ ., data = longley, lambda = gs)
select(m)                                        # HKB, L-W and GCV choices of lambda
matplot(gs, t(m$coef), type = "l", lty = 1, lwd = 2,
        xlab = "ridge penalty lambda", ylab = "coefficient (standardized predictors)")
abline(v = c(0.0057, 0.0068, 0.0527), lty = c(3, 2, 4), col = "gray")
abline(h = 0)
legend("topright", legend = rownames(m$coef), col = 1:6, lty = 1, lwd = 2, cex = 0.8)
