# ANCOVA toy example: salary against working years by gender
Salary <- c(80, 50, 30, 20, 60, 78, 43, 103, 48, 80)
years <- c(5, 3, 2, 1, 4, 3, 1, 5, 2, 4)
gender <- factor(rep(c("F", "M"), each = 5))
fit <- lm(Salary ~ years + gender)          # common slope model
par(mfrow = c(1, 2))
boxplot(Salary ~ gender, main = "Ignoring years")
plot(years, Salary, col = as.integer(gender), pch = 19,
     main = "Common-slope fit")
b <- coef(fit)
abline(b[1], b[2], col = 1)
abline(b[1] + b[3], b[2], col = 2)
abline(v = mean(years), lty = 2)
points(rep(mean(years), 2), b[1] + b[2] * mean(years) + c(0, b[3]),
       pch = 23, bg = 1:2, cex = 1.5)
legend("topleft", levels(gender), col = 1:2, pch = 19)
