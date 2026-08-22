// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract NexoraPerpetual {
    struct Position {
        uint256 entryPrice;
        uint256 collateral;
        uint256 leverage;
        uint256 positionSize;
        uint256 maintenanceMargin;
        bool active;
    }
    uint256 public currentEthPrice;
    mapping(address => uint256) public balances;
    mapping(address => Position) public positions;
    event BalanceDeposited(address indexed user, uint256 amount);
    event PositionOpened(
        address indexed user,
        uint256 entryPrice,
        uint256 collateral,
        uint256 leverage,
        uint256 positionSize,
        uint256 maintenanceMargin,
        bytes32 zkProofHash
    );
    event PriceUpdated(uint256 newPrice);
    event PositionLiquidated(
        address indexed user,
        uint256 collateralLost,
        uint256 liquidationPrice
    );
    event PositionClosed(address indexed user, int256 pnl, uint256 settledBalance);
    constructor(uint256 initialEthPrice) {
        currentEthPrice = initialEthPrice;
    }
    function depositSimulation(uint256 amount) external {
        balances[msg.sender] += amount;
        emit BalanceDeposited(msg.sender, amount);
    }
    function openPosition(
        uint256 collateral,
        uint256 leverage,
        uint256 maxAllowedLeverage,
        uint256 maintenanceMarginPct,
        bytes32 zkProofHash
    ) external {
        require(!positions[msg.sender].active, "Position already active");
        require(leverage <= maxAllowedLeverage, "Requested leverage exceeds risk limit");
        require(balances[msg.sender] >= collateral, "Insufficient balance");
        balances[msg.sender] -= collateral;
        uint256 positionSize = collateral * leverage;
        uint256 maintenanceMargin = (collateral * maintenanceMarginPct) / 100;
        positions[msg.sender] = Position({
            entryPrice: currentEthPrice,
            collateral: collateral,
            leverage: leverage,
            positionSize: positionSize,
            maintenanceMargin: maintenanceMargin,
            active: true
        });
        emit PositionOpened(
            msg.sender,
            currentEthPrice,
            collateral,
            leverage,
            positionSize,
            maintenanceMargin,
            zkProofHash
        );
    }
    function updatePrice(uint256 newPrice) external {
        currentEthPrice = newPrice;
        emit PriceUpdated(newPrice);
    }
    function checkLiquidation(address user) public view returns (bool) {
        Position memory pos = positions[user];
        if (!pos.active) return false;
        int256 pnl = (int256(pos.positionSize) * (int256(currentEthPrice) - int256(pos.entryPrice))) / int256(pos.entryPrice);
        int256 currentEquity = int256(pos.collateral) + pnl;
        return currentEquity <= int256(pos.maintenanceMargin);
    }
    function liquidate(address user) external {
        require(positions[user].active, "No active position");
        require(checkLiquidation(user), "Margin healthy; cannot liquidate");
        uint256 lostCollateral = positions[user].collateral;
        positions[user].active = false;
        emit PositionLiquidated(user, lostCollateral, currentEthPrice);
    }
    function getPosition(address user) external view returns (Position memory) {
        return positions[user];
    }
    function getBalance(address user) external view returns (uint256) {
        return balances[user];
    }
}